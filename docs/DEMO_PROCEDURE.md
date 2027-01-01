# Demonstration procedure

## Before
- Battery charged (> 11 V: `ros2 topic echo /battery_state --once | grep voltage`).
- PC and Pi on the **same** phone hotspot (2.4 GHz); `wsl --shutdown` if the network changed.
- Robot placed **on the start point marked on the floor**, front (side opposite the ball caster) in the direction of the arrow.

## Steps
| Step | Where | Command | Check |
|---|---|---|---|
| 1 | Pi | `./robot_bringup.sh` (copied once with `scp scripts/ros/robot_bringup.sh ubuntu@<ip>:~`) | `diff_drive_controller: Run!`, no `no status packet` error |
| 2 | PC | `./scripts/ros/check_link.sh` | `/scan`, `/odom` ≈ 20 Hz, voltage > 11 V |
| 3 | PC (A) | `./scripts/ros/start_navigation.sh maps/robot/polytech_robot_edited.yaml` | Navigation 2 panel: active / active |
| 4 | PC (B) | `./scripts/ros/set_initial_pose.sh` | scan aligned on the walls, particles grouped |
| 5 | PC (B) | `./scripts/ros/block_unknown.sh` | `Set parameter successful` |
| 6 | PC (C) | `./scripts/ros/record_demo.sh` | rosbag recording |
| 7 | RViz | Nav2 Goal in 5–10 m steps up to the end of the corridor and back | `SUCCEEDED` for each goal |
| 8 | Corridor | box ≥ 20 cm placed on the path | avoidance, replanning |

## Stopping
- Ctrl+C on the goal, or `./scripts/ros/emergency_stop.sh`; hardware: OpenCR switch.
- End: Ctrl+C on Nav2 and on the bringup, then `sudo shutdown now` on the Pi before cutting the power.

## Simulation (milestone 2.1)
```bash
source scripts/ros/pc_env.sh
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py                 # terminal A
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True   # terminal B
./scripts/ros/set_initial_pose.sh -2.0 -0.5                               # terminal C
```
