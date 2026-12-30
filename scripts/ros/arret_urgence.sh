#!/bin/bash
# Arrêt logiciel : coupe le contrôleur Nav2 puis publie des vitesses nulles pendant 3 s.
# Arrêt matériel : interrupteur de l'OpenCR sur OFF.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
pkill -f controller_server; pkill -f behavior_server; pkill -f bt_navigator
timeout 3 ros2 topic pub -r 10 /cmd_vel geometry_msgs/msg/Twist "{}"
echo "Robot arrêté."
