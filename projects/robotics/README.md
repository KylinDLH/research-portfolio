# Robotics projects

## Optical-flow recovery

**University of Electronic Science and Technology of China, research assistant, September–November 2026.** I worked on C firmware for a tethered UAV using an STM32F405 and FreeRTOS. An intermittent sensor fault exposed a timing bug. A brief valid observation could reset the continuous-loss timer even when most recent observations were unreliable.

I changed the recovery logic to account for accumulated invalid time and distinguish fresh observations from repeated frames. I reproduced the earlier failure with injected sensor sequences and checked the revised behavior, including timestamp wraparound. After compiling and flashing the firmware, I verified the complete 1 MiB flash read-back. The evidence for this change comes from regression tests and board-level verification.

[Team firmware repository](https://github.com/Josezs/f570) (collaborator access).

## Strawberry grasping

**XJTLU Summer Undergraduate Research Fellowship, March–June 2025.** I worked on strawberry detection and localization for a mobile manipulator, prepared image annotations, and investigated missed detections under occlusion and changes in viewpoint. During ROS 2 integration, we followed each detection into the grasping workflow to distinguish recognition failures from cases where the robot identified the fruit but failed to pick it up. The team demonstrated recognition and grasping on the physical robot.
