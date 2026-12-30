#!/bin/bash
# Donne à AMCL la position de départ du robot.
# Usage :
#   ./pose_initiale.sh                  -> origine de la carte (robot sur le point de départ)
#   ./pose_initiale.sh X Y              -> position (X, Y), cap 0
#   ./pose_initiale.sh X1 Y1 X2 Y2      -> position (X1, Y1), cap vers le point (X2, Y2)
# Les coordonnées s'obtiennent avec RViz « Publish Point » + `ros2 topic echo /clicked_point --once`.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
X=${1:-0.0}; Y=${2:-0.0}; X2=${3:-}; Y2=${4:-}
read QZ QW CAP <<< $(python3 -c "
import math
x, y = $X, $Y
cap = math.atan2(${Y2:-$Y} - y, ${X2:-$X+1} - x)
print(f'{math.sin(cap/2):.4f} {math.cos(cap/2):.4f} {math.degrees(cap):.0f}')")
echo "Position initiale : x=$X y=$Y cap=${CAP} deg"
ros2 topic pub -1 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped "{header: {frame_id: map}, pose: {pose: {position: {x: $X, y: $Y, z: 0.0}, orientation: {z: $QZ, w: $QW}}, covariance: [0.1,0,0,0,0,0, 0,0.1,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,0.05]}}"
