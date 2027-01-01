#!/bin/bash
# Sends a navigation goal. Usage: ./send_goal.sh X Y
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
[ $# -lt 2 ] && { echo "Usage: $0 X Y"; exit 1; }
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: map}, pose: {position: {x: $1, y: $2, z: 0.0}, orientation: {w: 1.0}}}}" --feedback
