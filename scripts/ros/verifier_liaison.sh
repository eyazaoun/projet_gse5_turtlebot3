#!/bin/bash
# Vérifie côté PC que les données du robot arrivent (Wi-Fi + DDS).
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
ros2 daemon stop >/dev/null; ros2 daemon start >/dev/null
echo "== Topics du robot =="; ros2 topic list | grep -E "scan|odom|cmd_vel|battery" || echo "AUCUN : vérifier bringup, réseau, ROS_DOMAIN_ID"
echo "== Fréquence /odom (5 s) =="; timeout 5 ros2 topic hz /odom | tail -n 2
echo "== Batterie =="; timeout 5 ros2 topic echo /battery_state --once | grep -m1 voltage
