#!/bin/bash
# Téléopération clavier : w/x avancer/reculer, a/d tourner, s arrêt.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
ros2 run turtlebot3_teleop teleop_keyboard
