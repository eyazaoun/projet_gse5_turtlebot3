#!/bin/bash
# Interdit au planificateur de passer par les zones inconnues (escaliers, vides non vus par le lidar).
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
ros2 param set /planner_server GridBased.allow_unknown false
