# Linhua Dong

I’m an Information and Computing Science undergraduate at Xi’an Jiaotong-Liverpool University. I work on perception for robots and historical documents. My recent projects ask when a controller can trust a sensor again, which grasp a robot should try next, and how to tell whether vectorization erased part of a character.

## Selected work

| Project preview | Contribution and result |
|:---|:---|
| [<img src="gallery/optical-flow-replay.png" alt="Before and after the optical-flow firmware fix, tested on the same intermittent signal" width="370">](projects/robotics/#optical-flow-recovery) | **When should a UAV trust its optical-flow sensor again?** · Embedded C, STM32, FreeRTOS<br><br>At UESTC, I traced a timing bug to short pulses that kept resetting a loss timer. In a host replay, both firmware versions saw a valid pulse at 200 ms. The old gate accepted it. My revised gate waited for sustained recovery at 440 ms.<br><br>[Read the fault investigation](projects/robotics/#optical-flow-recovery) · [Inspect the replay data](projects/robotics/recovery-replay.csv) |
| [<img src="projects/dgposegrasp/matched-scorers.png" alt="Matched grasp scorer comparison across five simulation seeds" width="370">](projects/dgposegrasp/) | **DGPoseGrasp** · First author, IEEE ROBIO 2026 (accepted)<br><br>I studied whether a robot could learn from the grasps it actually attempted. With the proposal generator fixed, our uncertainty-aware scorer achieved 69.4% success in simulated pile scenes, compared with 67.9% for the matched online MLP across five seeds.<br><br>[See the method and results](projects/dgposegrasp/) · [Inspect Table I data](projects/dgposegrasp/matched-scorers.csv) |
| [<img src="gallery/seal-detail.jpg" alt="Magnified stroke contours from the same small seal script glyph across extraction methods" width="370">](projects/glyph-vectorization/) | **Preserving small seal script in editable SVG** · First-author research<br><br>I built paired training data and measured how much visible ink each method lost. On 100 new degradation instances of training-covered fonts and glyphs, the adapted model omitted 4.23% of reference ink. DocRes + Potrace omitted 16.48%.<br><br>[See the visual comparison](https://github.com/KylinDLH/detail-preserving-glyph-vectorization) · [Read the evaluation code](projects/glyph-vectorization/compare_rasters.py) |

## Research collaborations

- **ReDraw** · Second author. I prepared paired data and baseline comparisons, helped write the dataset section, and drew figures for the study. [Data pipeline and preprint](projects/redraw/)
- **Dunhuang manuscripts** · I linked glyphs to their manuscript pages and investigated how to generate a held-out character from handwriting references. [Search interface and SVG audit code](projects/dunhuang/#visual-database) · [Generation experiments](projects/dunhuang/#reference-conditioned-generation)
- **Strawberry grasping** · I developed the visual detector and helped connect detections to a ROS 2 mobile manipulator for a physical picking demonstration. [Robot integration](projects/robotics/#strawberry-grasping)

## Software you can explore

| Project | Open the work |
|---|---|
| Specialist consultation booking · Java/Spring Boot | [Booking service](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/main/java/com/cpt202/booking/service/BookingService.java) · [Team workflow and tests](projects/software/#specialist-consultation-booking) |
| PuPath · mobile campus navigation | [Try the prototype](https://xjtlu25-26-cpt208-groupb3-4.github.io/PuPath/) · [My role and the team’s design process](projects/software/#pupath-campus-navigation) |
| Java graph algorithms · routing via intermediate stops | [View a computed route](gallery/java-route.svg) · [Read the implementation](projects/software/#java-algorithms-and-visualization) |
| EEG features · MATLAB | [Band-power extractor and map](projects/software/#eeg-feature-exploration) |
| Exploratory data analysis | [University rankings](projects/software/#ranking-data-audit) · [Image dataset audit](projects/software/#image-dataset-audit--work-in-progress) |

**Related invention.** Third inventor on a published Chinese patent application for heart-rate abnormality classification using transfer learning and dynamic graph convolution. [CN120514393A](https://patents.google.com/patent/CN120514393A/en)
