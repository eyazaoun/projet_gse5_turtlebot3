#!/bin/bash
# Cartographie avec le robot (Cartographer + odométrie des roues + RViz).
# Robot posé sur le point de départ marqué au sol ; piloter avec teleop.sh dans un autre terminal.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
pkill -f map_server; pkill -f amcl; pkill -f rviz2
ros2 launch turtlebot3_cartographer cartographer.launch.py
