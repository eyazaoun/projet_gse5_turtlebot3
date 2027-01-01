# Problems met and solutions

| Symptom | Cause | Solution |
|---|---|---|
| RViz crashes (D3D12, exit -11) | GPU rendering under WSL | `export LIBGL_ALWAYS_SOFTWARE=1` |
| `/dev/ttyUSB0` missing in WSL | USB not forwarded | `usbipd attach --wsl --busid X-Y` (admin PowerShell) |
| `/scan` empty with RPLidar / hls_lfcd | wrong driver | lidar is an LDS-02 → `ld08_driver` |
| RViz "No map received" | QoS | Map → Durability Policy = *Transient Local* |
| Whole map shown as "free" in RViz | `free_thresh 0.25` > 0.196 (grey 205) | `free_thresh: 0.19` |
| apt cannot find ROS on the Pi | 32-bit image (armhf) | Ubuntu Server **64-bit** |
| Pi unreachable during the build | RAM full | 2 GB swap, `--parallel-workers 1`, tmux |
| `certificate not yet valid` (wget/git) | wrong Pi clock | `sudo date -s ...` / `timedatectl set-ntp true` |
| `No such file: xacro` at bringup | ros-base dependencies | `rosdep install --from-paths src --ignore-src -r -y` |
| `Failed connection with Devices` | OpenCR firmware | reflash (`update.sh ... burger.opencr`) |
| `There is no status packet` then crash | low battery / OpenCR USB | full battery, switch OFF/ON, cable |
| WSL does not see the Pi topics | WSL2 NAT / network changed | `networkingMode=mirrored`, `wsl --shutdown`, same Wi-Fi |
| Navigation: "Frame [map] does not exist" | AMCL has no initial pose | `set_initial_pose.sh` or 2D Pose Estimate |
| Navigation ignores the goals | Nav2 paused | *Resume* / *Startup* button |
| Robot localized at 180° | symmetric corridor, map taken by hand | map remade with the robot, start on the origin |
| Robot bumps into the stairs | 2D lidar only sees the bottom of the steps | stairs marked on the map + `allow_unknown false` |
