#!/bin/bash
# Sauvegarde la carte en cours (Cartographer toujours lancé).
# Usage : ./sauvegarder_carte.sh maps/robot/polytech_robot
# free_thresh = 0.19 : l'inconnu (205 -> 0.196) n'est pas lu comme libre.
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env_pc.sh"
[ -z "$1" ] && { echo "Usage : $0 chemin/nom_carte (sans extension)"; exit 1; }
ros2 run nav2_map_server map_saver_cli -f "$1" --free 0.19 --occ 0.65
