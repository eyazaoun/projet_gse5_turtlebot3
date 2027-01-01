# Traceability matrix — project milestones

| Milestone | Requirement | Implementation | Files / evidence | Validation | Status |
|---|---|---|---|---|---|
| 1.1 | ROS 2 on the PC | ROS 2 Humble, Ubuntu 22.04 on WSL2 | `docs/INSTALLATION.md` | `ros2 --help`, talker/listener demo | ✅ |
| 1.2 | ROS 2 lidar demo | LDS-02 + `ld08_driver`, `/scan` ≈ 8–10 Hz | `scripts/ros/start_slam_lidar_only.sh` | `ros2 topic hz /scan` | ✅ |
| 1.3 | Lidar + map display (Cartographer) | lidar-only Cartographer + RViz | `config/cartographer/lidar_only.lua` | map shown in RViz | ✅ |
| 1.4 | First map of Polytech | `polytech_0` (lidar carried by hand) | `maps/lidar_only/` | report, Figure 2 | ✅ |
| 2.1 | Gazebo simulation | `turtlebot3_world` + Nav2 | `docs/DEMO_PROCEDURE.md` §Simulation | RViz/Gazebo screenshots | ✅ |
| 2.2 | Ubuntu/ROS 2 on microSD (Pi 4) | Ubuntu Server 22.04 64-bit, ROS 2 ros-base, TurtleBot3 workspace | `docs/INSTALLATION.md` §Pi | `uname -m` = aarch64, colcon OK | ✅ |
| 2.3 | Wi-Fi Pi ↔ PC | phone hotspot, DDS domain 30, WSL mirrored | `config/wsl/`, `scripts/ros/check_link.sh` | Pi topics visible from WSL | ✅ |
| 2.4 | SLAM displayed on the remote PC | Cartographer (PC) + bringup (Pi) | `scripts/ros/start_slam.sh` | map built live in RViz | ✅ |
| 2.5 | Teleoperation from the PC | `teleop_keyboard` | `scripts/ros/teleop.sh` | robot driven in the corridor | ✅ |
| 2.6 | Full map saved | `polytech_robot`, then `polytech_robot_edited` | `maps/robot/`, `scripts/map_tools/png_to_map.py` | `.pgm/.yaml`, `free_thresh 0.19` | ✅ |
| 3.1 | Navigation from the PC on the Polytech maps | Nav2 (AMCL, planner, controller, costmaps) | `scripts/ros/start_navigation.sh`, `set_initial_pose.sh` | goals reached, `SUCCEEDED` | ✅ |
| 3.2 | Final real-time demo + video | 4 circuits in the corridor, up to the whole hallway | `videos/README.md`, rosbags | video | ✅ (obstacle test: [to be completed]) |
| 3.3 | Report, videos, Git repository | this repository | `docs/report/`, `README.md` | public repository | [to be completed] |

## Derived technical requirements

| Id | Requirement | Means | Verification |
|---|---|---|---|
| R1 | The robot does not plan outside the mapped area | `free_thresh 0.19`, `allow_unknown false` | Nav Goal in a grey area is rejected |
| R2 | The robot does not enter the stairs | stairs drawn on the map by hand (`png_to_map.py`) | goal behind the stairs: detour or clean failure |
| R3 | Avoidance of unexpected obstacles | obstacle layers of the costmaps (lidar) | box ≥ 20 cm placed on the path |
| R4 | Reliable localization at start | map origin = start point marked on the floor | scan aligned on the walls after `set_initial_pose.sh` |
| R5 | Emergency stop | `emergency_stop.sh`, OpenCR switch | robot still in < 1 s |
