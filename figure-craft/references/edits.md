# Worked edits

Use these to decide which information survives simplification. Examples describe design choices, not fixed figure templates.

## A branch can replace a paragraph

A diagnostic workflow starts from shared initial weights. An overloaded draft puts “Run a training experiment”, “Record a single learning step” and “Analyze the recorded parameter update” into three sequential cards. The sequence implies that the analysis consumes training history.

Split at the initial model. The Run branch ends with the trained model and a test readout. The Record branch ends with a single-step computation trace. Only that trace connects to RulePrism, which reveals dependencies of one highlighted ΔW. Try just **Run**, **Record** and **RulePrism**. Keep a small step index or ΔW if the trace is ambiguous. Avoid simulated result curves that could pass for measured data.

Check by covering the words. A viewer should still be able to trace what feeds RulePrism. If the viewer follows the wrong path, fix the topology before writing more copy.

## Compare feedback paths

For BP, FA and DFA, reuse the same aligned layers and forward pass. BP and FA both route feedback layer by layer. Preserve the difference between Wᵀ and fixed B where it matters. In DFA the output error projects directly to each hidden layer. Draw those destinations explicitly. With at least two hidden layers, the route itself can distinguish DFA from FA. Avoid assigning each method a separate color, shape and enclosing box.

For an overview of many models, make individual matched assets. Reuse scale, viewpoint and baseline. Keep highlighting on the assembly layer. Draw a recurrent connection only where one exists. The same neuron style across panels makes real changes in connectivity easier to see.

## Compare measurements

[View the before-and-after example](gallery/reduce-encodings.png). These are illustrative simulated curves. Both views use exactly the same values, axis limits and colors. In the draft, circles, triangles and dashes repeat the condition identity. In the revision, two plain strokes end in short labels. The axes already identify the variables, so the title adds nothing. Markers here were decorative. Keep markers when they locate actual observations against a fitted line.

Two mean time courses already differ by hue. Remove redundant circles, triangles and dashes. If endpoints are separable, put condition names there and remove the legend. Keep units, time zero and the meaning of uncertainty bands. If curves merge in print, try a single direct annotation or distinguish them with line style in place of hue. Preserve actual profiles and variance.

For a grid of stimulus-aligned heatmaps, share redundant labels and a colorbar only when units, limits and normalization match. Preserve alignments, sample sizes when relevant and the meaning of missing values. A diverging scale needs a meaningful center. An event at zero is different from an arbitrary grid line.

## Boundaries

- “去掉图上多余的字” permits a layout adjustment after trimming redundant copy. “只换配色” changes colors alone. “先给意见” means critique only.
- When a user wants an unlabeled illustration, keep identifiers separately if useful. If removing a label would change a scientific claim, explain the ambiguity or provide a separate labeled key.
- A schematic can stylize an object. A measured plot must keep the underlying values and relationships intact. Never fabricate data to fill a panel.
