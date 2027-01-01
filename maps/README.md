# Maps

Resolution 0.05 m/pixel; values: 0 = occupied, 205 = unknown, 254 = free; `free_thresh: 0.19`.

| File | Origin | Use |
|---|---|---|
| `lidar_only/polytech_0` | lidar only, carried by hand (Cartographer `lidar_only.lua`) | first map, bent corridor (report, Figure 2) |
| `robot/polytech_robot` | robot driven on the floor, Cartographer + odometry + IMU | reference map, never modified (report, Figure 3) |
| `robot/polytech_robot_edited` | `polytech_robot` + stairs and corridor edges drawn in Paint, converted by `png_to_map.py` | **demo map** (report, Figure 4) |

The origin (0, 0) of `polytech_robot*` is the start point marked on the floor.
