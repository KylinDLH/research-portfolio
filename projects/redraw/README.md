# ReDraw | Generating and editing historical glyphs as SVG

**Second author.** [From Restoration to Redrawing: Revitalizing Ancient Chinese Characters by SVG Code Generation and Editing](https://arxiv.org/abs/2611.24084).

The same damaged input admits several valid outputs depending on the task. Faithful extraction retains a visible gap. Conservative refinement removes small defects while retaining the stroke structure. Completion can introduce missing strokes. Comparing a prediction to a target from another task can reward an edit that the task explicitly forbids.

I worked with a doctoral researcher on paired data and baseline evaluation. I checked full sample identifiers to align input images, SVG references, and outputs across degradation variants. I assembled quantitative comparisons and qualitative panels, drafted the English dataset section, and prepared editable pipeline diagrams. The linked public preprint gives the full author list and the team's method and results.

![Paired inputs and supervision for the three ReDraw tasks](../../gallery/redraw-pairs.jpg)

[Figure 2, Zhang, Dong et al.](https://arxiv.org/html/2611.24084v1#S2.F2) follows the ink, degradation, and material layers that produce a degraded image and its corresponding targets. [Figure 4](https://arxiv.org/html/2611.24084v1#S3.F4) shows the qualitative comparisons.
