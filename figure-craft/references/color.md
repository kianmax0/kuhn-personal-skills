# Choosing color on the figure

Start with the role, then choose hues. Make a monochrome pass unless matching an established figure family. Paper, ink and context often do most of the work. Color may carry a variable, connect distant objects or guide attention. If none applies, omit it.

## Choose by purpose

| Need | Starting point | Check |
| --- | --- | --- |
| One important route or population | Neutral structure and one accent, e.g. `vermilion` or `ink-blue` | Does the accent fall on the mechanism, or on an incidental large area? |
| Two peer conditions | Two hues with comparable weight, e.g. `blue-clay` or `teal-ochre` | Neither group should look like the winner by design. Keep marks identical. |
| Several nominal groups | Try `muted.categories` only for the groups needed | At final size, check pairs, crowded regions and crossings. Consider aligned panels if separation fails. |
| Magnitude or probability | Use a perceptually ordered sequential map such as cividis with a labeled scale | Check endpoints, normalization and missing data. Never interpolate the categorical list. |
| Signed difference | Use a diverging map with a justified midpoint and explicit limits | Make the neutral point legible. Do not shift the midpoint to improve aesthetics. |

[Palette values](../assets/palettes.json) are starting points. They are neither publisher specifications nor user-approved favorites. A strong hue in a tiny synapse can be appropriate where the same hue across a large region would dominate. Inspect line weight, colored area, whitespace and adjacency in the reference. Avoid arbitrary gradients, rainbow cycles for unordered data, and defaulting to pastel backgrounds. Check text against the actual background. Reserve pale tones for fills, especially on white.

## Compare options with geometry locked

Look at the [original FA and DFA example](../assets/feedback.svg) and [six rendered alternatives](gallery/palette-proof.png). In the example, a and b stand for the forward and feedback paths. The method changes the route. The color mapping stays fixed across methods. Grayscale is viable here. Graphite with vermilion makes the return path especially easy to follow. Treat both as candidates.

For a real task, apply the candidates to the user's own figure. Keep data, dimensions, labels, stroke widths, opacities and camera fixed. Change only the role-to-color map. Select by reading the figure at the target size. A palette sheet of swatches alone cannot test the size or placement of color. A separately designed gray theme is not a grayscale print simulation of a chosen color version.

- **Plots and drawing code** — read the JSON once, pass one dictionary into the same draw function, and rerender. Lock the data, random seed, limits and layout. For categorical series use the same marker or no marker. Do not replace a meaningful continuous colormap with a theme.
- **Image generation** — for a stable comparison use a fixed composition or editable layers. Independent regenerations can change anatomy and geometry. Describe them as concept alternatives if geometry differs.
- **Editable SVG** — use the optional script below. Other tools can use the same values directly.

## SVG proof tool

From this skill's directory, try the bundled example with Python 3 and `rsvg-convert` on PATH. Choose a fresh output path in a scratch or project output directory.

```sh
python3 scripts/palette_proof.py assets/feedback.svg "$TMPDIR/feedback-proof" \
  --palettes gray blue-clay vermilion --columns 1 --width 540
```

For another self-contained SVG, tag the actual paint attributes on a working copy. Leave the current colors as fallbacks, including those on any separate markers. Valid roles in the built-in themes are `ink`, `muted`, `a`, `b`, `a_light` and `b_light`. Use only the roles needed.

```xml
<path d="M10 10H90" stroke="#39759B" data-fc-stroke="a" fill="none"/>
<circle cx="90" cy="10" r="4" fill="#B85639" data-fc-fill="b"/>
```

The script targets `data-fc-fill`, `data-fc-stroke`, `data-fc-color` and `data-fc-stop-color`. It does not infer roles, recolor embedded pixels or override CSS. Use self-contained SVGs with presentation attributes, no external fonts or linked files, and verify that markers and inherited styles follow the intended colors. Use `--library` for a custom JSON mapping theme IDs to role dictionaries containing hex colors. Omit `--palettes` for all themes.

The new directory contains a white-backed `proof.png` and one SVG per theme. The source remains intact. Inspect the proof, then apply the selected colors in the original editable source for delivery. If the renderer or a suitable SVG is unavailable, use the native drawing tool directly. Never make palette tooling a prerequisite for designing the figure.
