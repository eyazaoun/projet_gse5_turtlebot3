#!/bin/bash
# Checks on the PC that the robot data arrives (Wi-Fi + DDS).
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
ros2 daemon stop >/dev/null; ros2 daemon start >/dev/null
echo "== Robot topics =="; ros2 topic list | grep -E "scan|odom|cmd_vel|battery" || echo "NONE: check bringup, network, ROS_DOMAIN_ID"
echo "== /odom rate (5 s) =="; timeout 5 ros2 topic hz /odom | tail -n 2
echo "== Battery =="; timeout 5 ros2 topic echo /battery_state --once | grep -m1 voltage
