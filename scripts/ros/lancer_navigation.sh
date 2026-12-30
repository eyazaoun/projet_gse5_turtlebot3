#!/bin/bash
# Navigation autonome Nav2 + RViz sur une carte de Polytech.
# Usage : ./lancer_navigation.sh [carte.yaml]   (défaut : maps/robot/polytech_robot_modif.yaml)
DIR="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$DIR/../.." && pwd)"; source "$DIR/env_pc.sh"
CARTE="${1:-$REPO/maps/robot/polytech_robot_modif.yaml}"
for n in rviz2 map_server amcl bt_navigator controller_server planner_server behavior_server \
         smoother_server velocity_smoother waypoint_follower lifecycle_manager cartographer; do
  pkill -f "$n" 2>/dev/null
done
sleep 3
echo "Carte : $CARTE"
echo "Ensuite (autre terminal) : scripts/ros/pose_initiale.sh puis scripts/ros/securite_escaliers.sh"
ros2 launch turtlebot3_navigation2 navigation2.launch.py map:="$CARTE"
