#!/bin/bash
# Lidar-only mapping (LDS-02 plugged into the PC through usbipd, no robot).
# Windows prerequisite (admin): usbipd attach --wsl --busid <id>
DIR="$(cd "$(dirname "$0")" && pwd)"; REPO="$DIR/../.."; source "$DIR/pc_env.sh"
sudo chmod 666 /dev/ttyUSB0
ros2 launch ld08_driver ld08.launch.py &
sleep 3
ros2 run cartographer_ros cartographer_node -configuration_directory "$REPO/config/cartographer" -configuration_basename lidar_only.lua &
ros2 run cartographer_ros cartographer_occupancy_grid_node -resolution 0.05 -publish_period_sec 1.0 &
rviz2
