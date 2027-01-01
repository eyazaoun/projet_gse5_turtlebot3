# Project history (traceability)

Format: date — project milestone — what was done / decided — related files.

## Part 1 — Lidar and map on the PC
- **Oct.–Nov. 2026** — 1.1/1.2 — ROS 2 Humble on WSL2 (Ubuntu 22.04). Lidar identified as **LDS-02**
  (header 0x54 0x2C at 115200 baud), driver `ld08_driver`; RPLidar and `hls_lfcd_lds_driver` ruled out.
- **Nov. 2026** — 1.3 — Cartographer + RViz on the PC (`config/cartographer/lidar_only.lua`).
  WSL fixes: `LIBGL_ALWAYS_SOFTWARE=1` (RViz crash), `usbipd` for USB.

## Part 2 — SLAM on the Raspberry Pi 4
- **Nov. 2026** — 2.1 — TurtleBot3 Gazebo simulation (`TURTLEBOT3_MODEL=burger`).
- **Nov. 2026** — 2.2 — Ubuntu Server 22.04: 32-bit image (armhf) replaced by **64-bit**; 2 GB swap
  (the build was filling the RAM); apt forced to IPv4 (phone hotspot).
- **Nov. 2026** — 2.3 — Wi-Fi through a phone hotspot; WSL2 in `mirrored` networking mode (`config/wsl/`).
- **24–25 Nov. 2026** — 1.4/2.6 (v1) — First lidar-only maps, lidar carried by hand (`maps/lidar_only/polytech_0`):
  the corridor bends for lack of odometry. `free_thresh` 0.25 → 0.19.
- **1 Dec. 2026** — 2.2 — Pi reflashed (SD card lost); Pi clock fixed (GitHub certificates rejected);
  `rosdep` (missing xacro); **OpenCR firmware flashed** (`jump_to_fw` OK).
- **7 Dec. 2026** — 2.4/2.5 — Full bringup OK, topics visible from WSL, teleoperation.
- **9–14 Dec. 2026** — 3.1 — Navigation on the lidar-only map: reversed localization (symmetric corridor,
  map taken with the lidar carried by hand). OpenCR crashes (`no status packet`) caused by the battery.
- **14 Dec. 2026** — 2.6 (v2) — **Map remade with the robot** driven on the floor: `maps/robot/polytech_robot`
  (origin = start point marked on the floor).

## Part 3 — Autonomous navigation
- **14–16 Dec. 2026** — 3.1 — Nav2 on `polytech_robot`, scripted initial pose (`set_initial_pose.sh`).
- **16 Dec. 2026** — 3.1 — The robot bumps into the stairs (partly seen by the 2D lidar):
  stairs and corridor edges drawn by hand in Paint, converted with `png_to_map.py` → `polytech_robot_edited`;
  `allow_unknown false`.
- **Dec. 2026** — 3.2 — Final demonstration filmed in the corridor: 4 circuits, up to the whole hallway.
- **[to be completed]** — 3.3 — Report, video, Git repository.
- **1 Jan. 2027** — 3.3 — Repository cleaned: only the map post-processing script and the maps used in the report are kept.
