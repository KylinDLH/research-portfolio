# DGPoseGrasp

*Linhua Dong, Zihang Peng, and Qujiang Lei. Accepted at IEEE ROBIO 2026, paper 142.* [Conference program](https://www.robio2026.org/ROBIO2026-Program.pdf)

A transparent object can yield unreliable depth even when the proposal generator produces a feasible grasp. We kept the proposal generator fixed and studied the decision that follows it. A neural mapper encodes each candidate's pose, local geometry, and upstream score. A two-layer variational deep Gaussian process estimates success and uncertainty. An upper-confidence-bound rule chooses a candidate. Every ten executed grasps, the scorer updates using the success or failure of the candidates actually attempted.

I pursued this work following my research internship at the International Academy of Artificial Intelligence Sciences and served as first author. The experiments below used Blender/PyBullet simulation.

![DGPoseGrasp system diagram with simulation views and grasp candidates](../../gallery/grasp-system.png)

Figure 1 from *DGPoseGrasp* (Dong, Peng, and Lei). Read from left to right. Rendered observations feed a frozen proposal generator. The learned scorer ranks the resulting poses, shown overlaid on the scene.

## How much did the scorer change the outcome?

![Matched-scorer means and standard deviations across five simulation seeds](matched-scorers.png)

Table I, matched online scorers. Entries give mean ± standard deviation across five seeds, in percent. SR measures successful attempts. DR measures objects cleared.

| Scorer | Pile SR | Pile DR | Packed SR | Packed DR |
|---|---:|---:|---:|---:|
| Online MLP | 67.9 ± 3.0 | 46.6 ± 3.7 | 82.9 ± 2.8 | 78.3 ± 2.7 |
| Single-layer SVGP | 68.8 ± 2.7 | 47.2 ± 3.9 | 83.6 ± 2.9 | 78.7 ± 2.6 |
| DGPoseGrasp | 69.4 ± 2.6 | 48.1 ± 3.8 | 84.3 ± 2.8 | 79.3 ± 2.4 |

The largest mean gain over the MLP was 1.5 percentage points, for pile-scene SR and DR. The smallest was 1.0 point, for packed-scene DR. All three rows use the same candidate generator and evaluation protocol. These are descriptive differences between reported means.

[Comparison data](matched-scorers.csv) · [Redraw the figure with Python and Matplotlib](plot_results.py)
