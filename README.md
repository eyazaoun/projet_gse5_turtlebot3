# Real-time indoor navigation of a TurtleBot3 — GSE5 project 2026-2027

Polytech Nice Sophia — GSE5, Embedded Systems minor
Team: Eya Zaoun, Olivia Muller — Robot no. [to be completed] — Supervisor: [to be completed]

TurtleBot3 **Burger** (Raspberry Pi 4 + OpenCR + **LDS-02** lidar) running **ROS 2 Humble**:
mapping of the Polytech corridors (Cartographer SLAM), map post-processing,
then **autonomous navigation** with Nav2 from a remote PC (Windows + WSL2) over Wi-Fi.

- Final report : [`docs/report/GSE5_TurtleBot3_report.pdf`](docs/report/GSE5_TurtleBot3_report.pdf)  
- Slides : [`docs/presentation/GSE5_TurtleBot3_slides.pdf`](docs/presentation/GSE5_TurtleBot3_slides.pdf)
- Demonstration videos: see [`videos/README.md`](videos/README.md)

---

## 1. Architecture
The system is split between the robot and a PC that talk to each other through ROS 2 over Wi-Fi (DDS domain 30, phone hotspot). On the robot, the Raspberry Pi 4 only drives the hardware: `turtlebot3_node` talks to the OpenCR board (motors, wheels and IMU) and publishes `/odom`, `/imu` and `/tf`, while `ld08_driver` reads the LDS-02 lidar and publishes `/scan` at 5 to 10 Hz. The heavy computation runs on the PC (Windows + WSL2). Cartographer first builds the map by SLAM; the map is then corrected by hand, with the stairs and corridor edges drawn as walls and converted back with `png_to_map.py`. Nav2 uses this map to localize the robot (AMCL), plan a path and send speed commands back to the robot on `/cmd_vel`. RViz2 is where we follow the robot and set the initial pose and the goals.
The Pi only drives the robot hardware; the heavy computation (SLAM, navigation, display) runs on the PC.

## 2. Repository layout

| Folder | Content |
|---|---|
| `config/cartographer/` | `lidar_only.lua`: Cartographer without odometry (lidar-only map) |
| `config/rviz/` | RViz configuration to view a map |
| `config/wsl/` | `.wslconfig` (*mirrored* networking, required to see the Pi from WSL) |
| `maps/lidar_only/` | first map, lidar carried by hand without odometry (`polytech_0`) |
| `maps/robot/` | maps made with the robot driven on the floor — **used for navigation** |
| `scripts/map_tools/` | map post-processing (Python) |
| `scripts/ros/` | launchers: bringup, mapping, navigation, initial pose, emergency stop… |
| `docs/` | installation, demo procedure, troubleshooting, traceability, report, images |
| `videos/` | links to the demonstration videos and rosbags |

## 3. Installation (summary)

Details: [`docs/INSTALLATION.md`](docs/INSTALLATION.md).

- **PC**: WSL2 Ubuntu 22.04, ROS 2 Humble, `ros-humble-navigation2`, `ros-humble-nav2-bringup`,
  `ros-humble-cartographer-ros`, TurtleBot3 packages built in `~/turtlebot3_ws`, `config/wsl/wslconfig.example` copied as `.wslconfig`.
- **Raspberry Pi 4**: Ubuntu Server 22.04 **64-bit**, ROS 2 Humble `ros-base`, `turtlebot3` (humble branch) + `ld08_driver`
  built in `~/turtlebot3_ws`, up-to-date OpenCR firmware, `ROS_DOMAIN_ID=30`, `LDS_MODEL=LDS-02`.

## 4. Running the full demonstration

Detailed procedure and checkpoints: [`docs/DEMO_PROCEDURE.md`](docs/DEMO_PROCEDURE.md).

```bash
# 1) Copy the script to the Pi (once), then run it on the Pi
scp scripts/ros/robot_bringup.sh ubuntu@<pi_ip>:~
ssh ubuntu@<pi_ip> ./robot_bringup.sh

# 2) On the PC (WSL), terminal A
./scripts/ros/check_link.sh
./scripts/ros/start_navigation.sh maps/robot/polytech_robot_edited.yaml

# 3) Terminal B — robot placed on the start point (map origin)
./scripts/ros/set_initial_pose.sh
./scripts/ros/block_unknown.sh

# 4) In RViz: "Nav2 Goal" on a point of the corridor — or:
./scripts/ros/send_goal.sh 5.78 -2.92

# Emergency stop
./scripts/ros/emergency_stop.sh        # or OpenCR power switch to OFF
```

## 5. Making a new map

```bash
./scripts/ros/start_slam.sh                        # terminal A (robot on the start point)
./scripts/ros/teleop.sh                            # terminal B: slowly, there and back
./scripts/ros/save_map.sh maps/robot/polytech_robot   # terminal C, before closing Cartographer
```

Post-processing (on a copy, the original is never modified): the stairs and the corridor edges are drawn
as walls by hand in an image editor (Paint), then `png_to_map.py` converts the edited PNG back into a ROS map.

```bash
cd maps/robot
python3 ../../scripts/map_tools/png_to_map.py edited.png polytech_robot polytech_robot_edited
```

## 6. Key technical choices

- **`free_thresh: 0.19`** in the `.yaml` files: with the default value 0.25, "unknown" pixels (205 → probability 0.196)
  were read as free and Nav2 could plan outside the mapped area.
- **Map remade with the robot**: the lidar-only map (lidar carried by hand) was distorted (no odometry) and
  taken at another height; AMCL got the corridor direction wrong.
- **Stairs drawn on the map by hand + `allow_unknown false`**: the 2D lidar (≈ 17 cm above the floor) only sees part
  of the steps and none of the drops; the costmap alone is not enough.
- **WSL2 in *mirrored* networking mode**: without it, DDS discovery between WSL and the Pi does not work.

## 7. Traceability

- [`CHANGELOG.md`](CHANGELOG.md): dated history of the steps, decisions and map versions.
- [`docs/TRACEABILITY.md`](docs/TRACEABILITY.md): matrix of project milestones → implementation → files → validation.
- [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md): problems met and their solutions.

## 8. References

- ROBOTIS TurtleBot3 e-Manual (Humble): https://emanual.robotis.com/docs/en/platform/turtlebot3/
- Nav2: https://docs.nav2.org/ — Cartographer ROS: https://google-cartographer-ros.readthedocs.io/
- Example repository: https://gitlab.polytech.unice.fr/bilavarn/SLAM_Lidar_Lite_V3_Cartographer
