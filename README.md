# Linhua Dong

I’m an Information and Computing Science undergraduate at Xi’an Jiaotong-Liverpool University. My computer vision research follows two questions. **How can a robot choose a grasp when transparent objects distort its depth readings? How much of a damaged character’s original ink survives when we turn it into a vector drawing?**

![Left, proposed and selected grasps on transparent objects in simulation. Right, a damaged small seal script glyph and a magnified detail of its vectorized strokes.](gallery/selected-research.jpg)

[IEEE ROBIO 2026 · first-author paper](projects/dgposegrasp/) · [SealGlyphPairs · first-author study](projects/glyph-vectorization/) · [ReDraw · second-author preprint](https://arxiv.org/abs/2611.24084)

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

### Dunhuang manuscripts · Tracing a generated character back to its sources

I built a browser that takes a reader from a character label to a specific glyph on its manuscript page. It indexes **9,845 character labels and 2.23 million image-to-source mappings**. In a related generation study, I fine-tuned FontDiffuser on 11,757 samples from 408 manuscripts and compared using one versus three handwriting references. One failure I examined was whether the model copied the shape of a reference character when only its writing style should transfer. [Manuscript browser and audit code](projects/dunhuang/#visual-database) · [Generation experiments](projects/dunhuang/#reference-conditioned-generation)

## Robotics in practice

- **Sensor recovery on an embedded flight controller** · Research assistant, UESTC. I traced an intermittent optical-flow timing bug in C and checked the fix by replaying the same synthetic sensor inputs against both versions. The replay shows exactly where the two versions diverge. [Timing trace and board verification](projects/robotics/#optical-flow-recovery)
- **Strawberry picking on a mobile manipulator** · Undergraduate research fellowship, XJTLU. I worked on detection and localization and traced detections through the ROS 2 grasping workflow. The team demonstrated recognition and picking on the physical robot. [Robot integration and my contribution](projects/robotics/#strawberry-grasping)

## Invention and software

- **Heart-rate abnormality classification** · Third inventor on a published Chinese patent application combining transfer learning and dynamic graph convolution. [Patent record, CN120514393A](https://patents.google.com/patent/CN120514393A/en)
- **Specialist consultation booking** · Java and Spring Boot. [Read the booking service](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/main/java/com/cpt202/booking/service/BookingService.java) · [Team workflow and tests](projects/software/#specialist-consultation-booking)
- **PuPath campus navigation** · A mobile web app for finding routes on campus. [Try the prototype](https://xjtlu25-26-cpt208-groupb3-4.github.io/PuPath/) · [My role in the team](projects/software/#pupath-campus-navigation)
- **Algorithms and data analysis** · [Java graph routing](projects/software/#java-algorithms-and-visualization) · [MATLAB EEG feature extraction](projects/software/#eeg-feature-exploration) · [University rankings analysis](projects/software/#ranking-data-audit) · [Image dataset audit](projects/software/#image-dataset-audit--work-in-progress)
