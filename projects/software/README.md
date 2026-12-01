# Software projects and applied computing

### Specialist consultation booking

I contributed to the Java/Spring Boot backend of a team booking system, including permissions, appointment-state handling, and deployment. Customers request consultations, specialists manage their availability, and administrators handle changes. The booking lifecycle provided a concrete setting for deciding which user could make each state transition. [Team implementation](https://github.com/XJTLU-CPT202-25-26-Group1/Test) · [Team requirements and project resources](https://github.com/XJTLU-CPT202-25-26-Group1/Specialist-Consultation-Booking-Resources)

![Team application showing the appointment operations dashboard and recent status changes](../../gallery/booking-dashboard.png)

The team’s dashboard shows the review queue and recent appointment decisions. My contribution was on the Java backend supporting permissions and state changes.

[Booking service implementation](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/main/java/com/cpt202/booking/service/BookingService.java) · [Corresponding service tests](https://github.com/XJTLU-CPT202-25-26-Group1/Test/blob/b15bd74ad35bb5f998247006fdd67d5fd86fcecd/src/test/java/com/cpt202/booking/booking/BookingServiceTest.java)

### Java algorithms and visualization

Our coursework project compared sorting and routing algorithms. The team implementation includes Dijkstra, Floyd–Warshall, BFS, and a dynamic-programming stage for ordering intermediate stops. Its test runner checks priority tie-breaking and unreachable paths. The repository includes build instructions, source, and datasets. [Original Java project](https://github.com/ZZH-0427/CPT204-Group-Project)

![Dijkstra route from L0001 via L0105 to L0101](../../gallery/java-route.svg)

Running the team's [path workflow](https://github.com/ZZH-0427/CPT204-Group-Project/blob/eb2a04156d7d051b32cc97363da9b731b7aefa8e/src/main/workflow/PathWorkflow.java) on the bundled data produced this route with total cost 39. The [SVG exporter](https://github.com/ZZH-0427/CPT204-Group-Project/blob/eb2a04156d7d051b32cc97363da9b731b7aefa8e/src/main/export/SvgExporter.java) lays out the visited nodes and labels each leg.

### PuPath campus navigation

I contributed to implementation, testing, and populating the campus guide for our CPT208 team’s mobile-first XJTLU campus tour. The [team contribution table](https://xjtlu25-26-cpt208-groupb3-4.github.io/campus-tour-portfolio/) records how we divided the work. Visitors can explore points of interest and follow routes for different campus tasks. The process portfolio records the user research, design alternatives, usability evaluation, and prototype iterations. [Try PuPath](https://xjtlu25-26-cpt208-groupb3-4.github.io/PuPath/) · [Team design portfolio](https://github.com/xjtlu25-26-cpt208-groupb3-4/campus-tour-portfolio)

<img src="../../gallery/pupath-map.jpg" alt="Revised PuPath campus map interface" width="260">

Revised map screen from the [team design portfolio](https://github.com/xjtlu25-26-cpt208-groupb3-4/campus-tour-portfolio/blob/038a7e8859a9c579bff39e0336c35325a9cb38e5/images/after-Map.jpg).

### Ranking-data audit

I analyzed the 2024 QS World University Rankings in Python. The analysis tracked missing values by country, checked anomalies, compared indicator correlations, and examined sensitivity to analysis choices. The associated notebook fed summary tables and charts into a research poster.

![QS ranking analysis comparing country means and plotting score against academic reputation](../../gallery/ranking-audit.png)

Each point in the right panel is a scored university. The fitted association with academic reputation is descriptive, since reputation also contributes to the overall score.

### EEG feature exploration

In a MATLAB laboratory project, I explored cross-subject EEG features with a self-organizing map. The analysis used 2,592 trials and 44 features. All 81 map units were active after 200 training epochs. I interpreted the clusters using purity, normalized mutual information, and adjusted Rand index on the analyzed data. These statistics describe cluster structure within the sample.

![Number of EEG trials mapped to each SOM unit](../../gallery/eeg-map.png)

[MATLAB feature extractor](local_logbandpower_features.m) is the function separated from the lab's reproducible script. It applies a Hann taper to each channel, calculates a one-sided periodogram, and integrates power in the supplied mu and beta bands. For 22 channels it returns 44 log-power values per trial. The laboratory workflow included AI-assisted development.

### Image dataset audit · work in progress

In an undergraduate computer vision project, I examined image dimensions, RGB values, and lesion annotations in the training partition. I used validation and test partitions for split-size checks. The completed artifact at this stage is an exploratory analysis notebook.

![Bar chart of 1,905 landscape, 621 portrait, and 89 square training images](../../gallery/plant-image-audit.png)

I plotted the original image shapes from the saved audit of 2,615 plant-disease training images. The variation in shape is relevant when choosing how to resize an image before classification.
