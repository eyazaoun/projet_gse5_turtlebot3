#!/bin/bash
# Gives AMCL the robot start pose.
# Usage:
#   ./set_initial_pose.sh                 -> map origin (robot on the start point)
#   ./set_initial_pose.sh X Y             -> position (X, Y), heading 0
#   ./set_initial_pose.sh X1 Y1 X2 Y2     -> position (X1, Y1), heading towards point (X2, Y2)
# Coordinates come from RViz "Publish Point" + `ros2 topic echo /clicked_point --once`.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/pc_env.sh"
X=${1:-0.0}; Y=${2:-0.0}; X2=${3:-}; Y2=${4:-}
read QZ QW HEADING <<< $(python3 -c "
import math
x, y = $X, $Y
yaw = math.atan2(${Y2:-$Y} - y, ${X2:-$X+1} - x)
print(f'{math.sin(yaw/2):.4f} {math.cos(yaw/2):.4f} {math.degrees(yaw):.0f}')")
echo "Initial pose: x=$X y=$Y heading=${HEADING} deg"
ros2 topic pub -1 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped "{header: {frame_id: map}, pose: {pose: {position: {x: $X, y: $Y, z: 0.0}, orientation: {z: $QZ, w: $QW}}, covariance: [0.1,0,0,0,0,0, 0,0.1,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0.05]}}"
