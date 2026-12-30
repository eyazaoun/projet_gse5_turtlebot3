#!/bin/bash
# À lancer SUR LE RASPBERRY PI (ssh ubuntu@<ip_du_pi>).
# Démarre le robot (OpenCR + lidar LDS-02) dans une session tmux "robot",
# pour qu'il continue de tourner si la connexion SSH coupe.
export ROS_DOMAIN_ID=30 TURTLEBOT3_MODEL=burger LDS_MODEL=LDS-02
source /opt/ros/humble/setup.bash
source ~/turtlebot3_ws/install/setup.bash
pkill -f turtlebot3_ros 2>/dev/null
if tmux has-session -t robot 2>/dev/null; then
  echo "Session tmux 'robot' déjà active : tmux attach -t robot"
else
  tmux new -d -s robot "ros2 launch turtlebot3_bringup robot.launch.py"
  echo "Bringup lancé dans tmux. Voir : tmux attach -t robot  (sortir : Ctrl+B puis D)"
fi
