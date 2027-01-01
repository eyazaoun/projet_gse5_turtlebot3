#!/bin/bash
# Saves the current map (Cartographer still running).
# Usage: ./save_map.sh maps/robot/polytech_robot
# free_thresh = 0.19: unknown cells (205 -> 0.196) are not read as free.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
[ -z "$1" ] && { echo "Usage: $0 path/map_name (no extension)"; exit 1; }
ros2 run nav2_map_server map_saver_cli -f "$1" --free 0.19 --occ 0.65
