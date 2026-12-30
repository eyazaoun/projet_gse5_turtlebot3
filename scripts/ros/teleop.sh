#!/bin/bash
# Keyboard teleoperation: w/x forward/backward, a/d turn, s stop.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
ros2 run turtlebot3_teleop teleop_keyboard
