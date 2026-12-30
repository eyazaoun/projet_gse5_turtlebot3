#!/bin/bash
# Run ON THE RASPBERRY PI (ssh ubuntu@<pi_ip>).
# Starts the robot (OpenCR + LDS-02 lidar) in a tmux session named "robot",
# so that it keeps running if the SSH connection drops.
export ROS_DOMAIN_ID=30 TURTLEBOT3_MODEL=burger LDS_MODEL=LDS-02
source /opt/ros/humble/setup.bash
source ~/turtlebot3_ws/install/setup.bash
pkill -f turtlebot3_ros 2>/dev/null
if tmux has-session -t robot 2>/dev/null; then
  echo "tmux session 'robot' already running: tmux attach -t robot"
else
  tmux new -d -s robot "ros2 launch turtlebot3_bringup robot.launch.py"
  echo "Bringup started in tmux. View it: tmux attach -t robot  (detach: Ctrl+B then D)"
fi
