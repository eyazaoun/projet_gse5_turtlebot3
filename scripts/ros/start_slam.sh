#!/bin/bash
# Mapping with the robot (Cartographer + wheel odometry + RViz).
# Robot placed on the start point marked on the floor; drive it with teleop.sh in another terminal.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
pkill -f map_server; pkill -f amcl; pkill -f rviz2
ros2 launch turtlebot3_cartographer cartographer.launch.py
