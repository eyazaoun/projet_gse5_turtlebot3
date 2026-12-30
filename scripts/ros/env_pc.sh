#!/bin/bash
# Variables d'environnement communes côté PC (WSL2). À sourcer : `source scripts/ros/env_pc.sh`
source /opt/ros/humble/setup.bash
[ -f ~/turtlebot3_ws/install/setup.bash ] && source ~/turtlebot3_ws/install/setup.bash
export ROS_DOMAIN_ID=30              # identique sur le Pi
export TURTLEBOT3_MODEL=burger
export LIBGL_ALWAYS_SOFTWARE=1       # rendu logiciel : évite le crash RViz (D3D12) sous WSL
