# Linhua Dong

I’m an Information and Computing Science undergraduate at Xi’an Jiaotong-Liverpool University. My computer vision research follows two questions. **How can a robot choose a grasp when transparent objects distort its depth readings? How much of a damaged character’s original ink survives when we turn it into a vector drawing?**

![Left, proposed and selected grasps on transparent objects in simulation. Right, a damaged small seal script glyph and a magnified detail of its vectorized strokes.](gallery/selected-research.jpg)

[IEEE ROBIO 2026 · first-author paper](projects/dgposegrasp/) · [SealGlyphPairs · first-author study](projects/glyph-vectorization/) · [ReDraw · second-author preprint](https://arxiv.org/abs/2611.24084) · [Embedded Systems & Robotics](#robotics-in-practice)

## Selected research

### DGPoseGrasp · Learning which grasp to try next
**First author · Accepted at IEEE ROBIO 2026**

Transparent objects can distort depth readings. I studied whether a robot could make better choices by learning from its own attempts. We kept the grasp generator fixed and changed how its candidates were ranked. A Gaussian process estimated each grasp’s chance of success and its uncertainty. Every ten attempts, the scorer updated from the observed outcomes.

Across five simulation seeds, mean grasp success in piles was **69.4%**, compared with **67.9%** for a matched online neural baseline. In packed scenes, the corresponding rates were **84.3% and 82.9%**. [System diagram and experiment](projects/dgposegrasp/) · [Five-seed comparison data](projects/dgposegrasp/matched-scorers.csv)

### SealGlyphPairs · Preserving visible ink in small seal script
**First author · Dataset and image-to-SVG model**

A vector outline can look clean even after part of a stroke has vanished. I built **104,432 training pairs** that preserve the surviving ink as the target, adapted OmniSVG to these examples, and measured how much reference ink each method discarded. In the cover image, the orange box marks the source region enlarged in the vector detail.

On 100 fresh degradation examples drawn from fonts and glyphs covered during training, the adapted model omitted **4.23% of reference ink**, compared with **16.48%** for DocRes + Potrace. [Side-by-side outputs](https://github.com/KylinDLH/detail-preserving-glyph-vectorization) · [Evaluation code](projects/glyph-vectorization/compare_rasters.py)

### ReDraw · When should a missing stroke be filled?
**Second author · Public preprint**

For the same damaged character, a gap should remain open in a faithful tracing and may be filled in a reconstruction. I checked the alignment of degraded images, task-specific SVG targets, and baseline outputs so that comparisons rewarded the intended edit. I also drafted the English dataset section and prepared the pipeline diagrams and comparison panels. [Read the preprint](https://arxiv.org/abs/2611.24084) · [See the paired examples](projects/redraw/)

[![How ReDraw pairs damaged inputs with different editing targets](gallery/redraw-pairs.jpg)](projects/redraw/)

### Dunhuang manuscripts · Tracing a generated character back to its sources

I built a browser that takes a reader from a character label to a specific glyph on its manuscript page. It indexes **9,845 character labels and 2.23 million image-to-source mappings**. In a related generation study, I fine-tuned FontDiffuser on 11,757 samples from 408 manuscripts and compared using one versus three handwriting references. One failure I examined was whether the model copied the shape of a reference character when only its writing style should transfer. [Manuscript browser and audit code](projects/dunhuang/#visual-database) · [Generation experiments](projects/dunhuang/#reference-conditioned-generation)

[![A Dunhuang character beside the manuscript page it came from, with its location marked](gallery/dunhuang-source-page.jpg)](projects/dunhuang/#follow-one-character-through-the-collection)

[Follow this character through the search interface](projects/dunhuang/#follow-one-character-through-the-collection) · [Compare generated handwriting with the historical examples](gallery/dunhuang-generation.jpg)

## Robotics in practice

| Flight controller | Mobile manipulator |
|:---|:---|
| [<img src="gallery/optical-flow-replay.png" height="140" alt="Timing trace from the controlled firmware replay">](projects/robotics/#optical-flow-recovery)<br>**[Embedded sensor recovery](projects/robotics/#optical-flow-recovery)**<br>UESTC research assistant. I reproduced an intermittent sensor fault and compared the original and revised firmware. | [<img src="gallery/strawberry-ros2.png" height="140" alt="ROS 2 perception-to-pick workflow schematic">](projects/robotics/#strawberry-grasping)<br>**[Strawberry picking](projects/robotics/#strawberry-grasping)**<br>XJTLU research fellowship. I followed detections into the physical picking workflow to distinguish recognition errors from failed grasps. |

## Invention and software

| | |
|:---|:---|
| [<img src="gallery/ecg-lead-graph.png" height="140" alt="Graph of ECG leads from the invention materials">](https://patents.google.com/patent/CN120514393A/en)<br>**[ECG lead-graph classification](https://patents.google.com/patent/CN120514393A/en)**<br>Third inventor, published application CN120514393A. The drawing shows how ECG leads are connected for graph convolution. | [<img src="gallery/booking-dashboard.png" height="140" alt="Appointment operations dashboard">](projects/software/#specialist-consultation-booking)<br>**[Consultation booking](projects/software/#specialist-consultation-booking)**<br>Java and Spring Boot. I worked on backend permissions and appointment state changes. |
| [<img src="gallery/pupath-map.jpg" height="140" alt="Mobile campus map screen">](projects/software/#pupath-campus-navigation)<br>**[PuPath campus navigation](projects/software/#pupath-campus-navigation)**<br>Interactive mobile campus guide. [Try the prototype](https://xjtlu25-26-cpt208-groupb3-4.github.io/PuPath/). | [<img src="gallery/java-route.svg" height="140" alt="Route computed by the team program">](projects/software/#java-algorithms-and-visualization)<br>**[Java graph routing](projects/software/#java-algorithms-and-visualization)**<br>The program finds a route through intermediate stops and exports the result as a diagram. |
| [<img src="gallery/eeg-map.png" height="140" alt="Map of EEG trial assignments">](projects/software/#eeg-feature-exploration)<br>**[EEG feature exploration](projects/software/#eeg-feature-exploration)**<br>A MATLAB map of 2,592 trials using 44 band-power features. | [<img src="gallery/ranking-audit.png" height="140" alt="Plots from the QS rankings analysis">](projects/software/#ranking-data-audit)<br>**[University rankings analysis](projects/software/#ranking-data-audit)**<br>A Python analysis of missing values, indicator correlations and country-level averages. |

**[Plant image dataset audit](projects/software/#image-dataset-audit--work-in-progress)** · I measured image dimensions and inspected lesion annotations in the training split.

[<img src="gallery/plant-image-audit.png" width="480" alt="Training image counts by image orientation">](projects/software/#image-dataset-audit--work-in-progress)
