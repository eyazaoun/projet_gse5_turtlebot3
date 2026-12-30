#!/bin/bash
# Autonomous navigation (Nav2 + RViz) on a map of Polytech.
# Usage: ./start_navigation.sh [map.yaml]   (default: maps/robot/polytech_robot_edited.yaml)
DIR="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$DIR/../.." && pwd)"; source "$DIR/pc_env.sh"
MAP="${1:-$REPO/maps/robot/polytech_robot_edited.yaml}"
for n in rviz2 map_server amcl bt_navigator controller_server planner_server behavior_server \
         smoother_server velocity_smoother waypoint_follower lifecycle_manager cartographer; do
  pkill -f "$n" 2>/dev/null
done
sleep 3
echo "Map: $MAP"
echo "Next (other terminal): scripts/ros/set_initial_pose.sh then scripts/ros/block_unknown.sh"
ros2 launch turtlebot3_navigation2 navigation2.launch.py map:="$MAP"
