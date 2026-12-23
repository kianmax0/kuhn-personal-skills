#!/usr/bin/env python3
"""Read current capacity and my queue on the selected remote sites via SSH."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import subprocess
import sys

SITES = {
    "cebsit": ("cebsit-public-cluster",),
    "yusi": ("yusi-lab",),
    "workstation": ("kuhn-ubuntu", "kuhn-ubuntu-remote"),
}

SLURM = """set -e
export LC_ALL=C
sinfo -N -O 'NodeList:0|,PartitionName:0|,Available:0|,StateLong:0|,Gres:0|,GresUsed:0|,CPUsState:0|,Memory:0|,AllocMem:0'
squeue --me -o '%i|%P|%j|%T|%M|%b|%R'
"""
WORKSTATION = """set -e
export LC_ALL=C
getconf _NPROCESSORS_ONLN
cat /proc/loadavg
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo
nvidia-smi --query-gpu=index,uuid,name,utilization.gpu,memory.used,memory.total --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
"""


def snapshot(site, interface):
    command = ["ssh", "-T", "-oBatchMode=yes", "-oClearAllForwardings=yes",
               "-oConnectTimeout=8", "-oStrictHostKeyChecking=yes"]
    query = WORKSTATION if site == "workstation" else SLURM
    if site == "yusi":
        query = 'command -v sinfo >/dev/null || export PATH="/opt/slurm/25.11/bin:$PATH"\n' + query
    if interface and site != "workstation":
        command.extend(["-B", interface])

    errors = []
    for alias in SITES[site]:
        try:
            result = subprocess.run(
                [*command, alias, "sh -s"], input=query, capture_output=True,
                text=True, errors="replace", timeout=20, check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            errors.append(f"{alias}: {exc}")
            continue
        if result.returncode == 0 and result.stdout.strip():
            return True, f"[{site} / {alias}]\n{result.stdout.rstrip()}"
        errors.append(f"{alias}: {result.stderr.strip() or 'no complete snapshot'}")
        if result.returncode != 255:
            break
    return False, f"[{site} / unknown]\n" + "\n".join(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sites", nargs="+", choices=tuple(SITES))
    parser.add_argument("--bind-interface", help="Network interface for Slurm SSH connections")
    args = parser.parse_args()
    sites = list(dict.fromkeys(args.sites))
    failed = False
    with ThreadPoolExecutor(max_workers=len(sites)) as pool:
        pending = [pool.submit(snapshot, site, args.bind_interface) for site in sites]
        for future in as_completed(pending):
            ok, report = future.result()
            print(report, file=sys.stdout if ok else sys.stderr, flush=True)
            failed |= not ok
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
