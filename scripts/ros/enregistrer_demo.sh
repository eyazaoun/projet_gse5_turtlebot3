#!/bin/bash
# Enregistre un rosbag de la démonstration (traçabilité des essais).
DIR="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$DIR/../.." && pwd)"; source "$DIR/env_pc.sh"
mkdir -p "$REPO/videos/bags"
ros2 bag record -o "$REPO/videos/bags/demo_$(date +%Y%m%d_%H%M)" \
  /scan /odom /tf /tf_static /plan /amcl_pose /cmd_vel
