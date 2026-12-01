# Robotics projects

## Optical-flow recovery

**Research assistant, University of Electronic Science and Technology of China · September–November 2026.** On the STM32F405 flight controller, a brief valid-looking optical-flow observation could reset the continuous-loss timer. I reproduced the fault with intermittent input, changed the C recovery logic, and verified the firmware build on the board.

![Three aligned traces showing valid input and acceptance before and after the fix](../../gallery/optical-flow-replay.png)

**Read the trace.** This is a host replay of the archived and revised C implementations with identical, synthetic inputs. A raised interval means that the input was marked valid or that the respective gate accepted it. The test begins with a healthy signal. From 60 ms onward, it alternates 60 ms of invalid input with 20 ms of apparent validity.

| Time | Input and observed behavior |
|---|---|
| 120 ms | Both versions accept the first short pulse. The revised logic still permits brief losses. |
| 200 ms | Both see another pulse. The old timer has reset. The revised gate has accumulated enough invalid time to require fresh evidence and rejects the pulse. |
| 400, 420, 440 ms | Three distinct valid frames arrive. The revised gate accepts the third at 440 ms, after 40 ms of sustained recovery. |

[Inspect all 93 timestamped inputs and outputs](recovery-replay.csv)

**Implementation and verification.** I accumulated invalid time since the last sustained recovery. After 100 ms of accumulated loss, recovery requires three distinct valid frame timestamps spanning at least 30 ms. Re-reading one frame on successive control ticks cannot satisfy that condition. The regression suite also exercised repeated timestamps and timer wraparound. I flashed the revised firmware and verified a full 1 MiB read-back. These results cover host tests and board programming. Flight performance remained unverified.

[Team firmware repository](https://github.com/Josezs/f570) (collaborator access).

## Strawberry grasping

**XJTLU Summer Undergraduate Research Fellowship, March–June 2025.** I worked on strawberry detection and localization for a mobile manipulator, prepared image annotations, and investigated missed detections under occlusion and changes in viewpoint. During ROS 2 integration, we followed each detection into the grasping workflow to distinguish recognition failures from cases where the robot identified the fruit but failed to pick it up. The team demonstrated recognition and grasping on the physical robot.

![Schematic following one strawberry through detection, localization, and a pick attempt](../../gallery/strawberry-ros2.png)

Workflow schematic of the integration checks we used on the ROS 2 project. A missed detection and a failed physical pick called for different follow-up tests.
