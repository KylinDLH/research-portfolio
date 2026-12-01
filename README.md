# Linhua Dong | Research & engineering portfolio

I study how computer vision systems use imperfect observations. In historical documents, a missing stroke can be evidence to preserve. In robotics, an uncertain grasp estimate can be tested through execution. My work spans both problems, from preparing reference data and designing evaluations to integrating sensors and debugging embedded software.

| Re-ranking robot grasps | Preserving a broken stroke |
|---|---|
| [![Grasp candidates and simulated observations from DGPoseGrasp](gallery/grasp-system.png)](projects/dgposegrasp/) | [![Local stroke details across vectorization methods](gallery/seal-detail.jpg)](projects/glyph-vectorization/) |
| [Paper figure and five-seed results](projects/dgposegrasp/) | [Compare the rasterized contours in Python](projects/glyph-vectorization/compare_rasters.py) |
| **Finding glyphs in a manuscript** | **Synthesizing supervision for ReDraw** |
| [![The Dunhuang manuscript search interface](gallery/manuscript-browser.png)](projects/dunhuang/) | [![ReDraw paired-data pipeline from the preprint](gallery/redraw-pairs.jpg)](projects/redraw/) |
| [Inspect SVG geometry](projects/dunhuang/inspect_svg.py) | [Figure 2 and public paper](https://arxiv.org/html/2611.24084v1#S2.F2) |

## Computer vision and robotics

| Project | My work | Explore |
|---|---|---|
| DGPoseGrasp · IEEE ROBIO 2026, first author | Re-ranked candidate grasps for transparent and reflective objects using uncertainty and simulated execution feedback. | [Matched experiments and results](projects/dgposegrasp/) |
| Small seal script vectorization · first-author research | Built paired raster/SVG data, adapted OmniSVG, and measured which ink marks disappeared during extraction. | [Evaluation example](projects/glyph-vectorization/) · [Visual comparisons](https://github.com/KylinDLH/detail-preserving-glyph-vectorization) |
| ReDraw · second author | Prepared paired data, checked baseline comparisons, and contributed the dataset text and figures for research on glyph extraction, refinement, and stroke completion. | [Contribution and preprint](projects/redraw/) |
| Dunhuang glyph generation | Adapted FontDiffuser for reference-conditioned generation and developed a three-reference evaluation protocol for ManuscriptVec. | [Experiments and evaluation](projects/dunhuang/#reference-conditioned-generation) |
| Dunhuang glyph database | Linked character variants and glyph crops to manuscript pages and regions for visual retrieval. | [Provenance and example query](projects/dunhuang/#visual-database) |
| Tethered UAV · UESTC research assistantship | Diagnosed intermittent optical-flow observations and verified a firmware fix on the embedded target. | [Engineering case study](projects/robotics/#optical-flow-recovery) |
| Strawberry grasping · XJTLU SURF | Developed visual detection and helped integrate it into a ROS 2 mobile-manipulator demonstration. | [Physical robot project](projects/robotics/#strawberry-grasping) |

## Software and applied computing

[Selected software projects](projects/software/) cover the specialist-consultation booking backend, Java routing and sorting algorithms, the PuPath campus navigation prototype, a university-ranking data audit, EEG feature analysis, and an image dataset audit. The project guide links to the original public team repositories and the live PuPath prototype.

| Project | Implementation | Output |
|---|---|---|
| Specialist appointments | [Spring Boot booking service](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/main/java/com/cpt202/booking/service/BookingService.java) | [Booking workflow tests](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/test/java/com/cpt202/booking/booking/BookingServiceTest.java) |
| Java routing | [Shortest-path workflow](https://github.com/ZZH-0427/CPT204-Group-Project/blob/eb2a04156d7d051b32cc97363da9b731b7aefa8e/src/main/workflow/PathWorkflow.java) | [Route via an intermediate stop](gallery/java-route.svg) |
| PuPath | [Team project](https://github.com/xjtlu25-26-cpt208-groupb3-4/PuPath) | [Live campus map](https://xjtlu25-26-cpt208-groupb3-4.github.io/PuPath/) · [Map screen](gallery/pupath-map.jpg) |
| EEG analysis | [MATLAB band-power extraction](projects/software/local_logbandpower_features.m) | [Self-organizing map hits](gallery/eeg-map.png) |
| University rankings | [Analysis notes](projects/software/#ranking-data-audit) | [Country means and academic reputation](gallery/ranking-audit.png) |

**Related invention.** Third inventor on a published Chinese patent application for heart-rate abnormality classification using transfer learning and dynamic graph convolution. [CN120514393A](https://patents.google.com/patent/CN120514393A/en)
