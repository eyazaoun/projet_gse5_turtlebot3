#!/bin/bash
# Forbids the planner from going through unknown areas (stairs, drops not seen by the lidar).
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
ros2 param set /planner_server GridBased.allow_unknown false
