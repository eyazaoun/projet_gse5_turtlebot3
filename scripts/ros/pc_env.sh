#!/bin/bash
# Common environment variables on the PC side (WSL2). Source it: `source scripts/ros/pc_env.sh`
source /opt/ros/humble/setup.bash
[ -f ~/turtlebot3_ws/install/setup.bash ] && source ~/turtlebot3_ws/install/setup.bash
export ROS_DOMAIN_ID=30              # same value on the Pi
export TURTLEBOT3_MODEL=burger
export LIBGL_ALWAYS_SOFTWARE=1       # software rendering: avoids the RViz crash (D3D12) under WSL
