#!/bin/bash
# Software stop: kills the Nav2 controller, then publishes zero velocity for 3 s.
# Hardware stop: OpenCR power switch to OFF.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
pkill -f controller_server; pkill -f behavior_server; pkill -f bt_navigator
timeout 3 ros2 topic pub -r 10 /cmd_vel geometry_msgs/msg/Twist "{}"
echo "Robot stopped."
