# Publishing the repository

Create an **empty** repository first (no README), on GitHub or on https://gitlab.polytech.unice.fr/.

```bash
cd ~/projet_gse5_turtlebot3
git init -b main
git add .gitignore && git commit -m "Ignore ROS 2 builds, logs, rosbags and Python caches"
git add config     && git commit -m "Configuration: lidar-only Cartographer and WSL2 mirrored networking"
git add maps       && git commit -m "Maps: first lidar-only map, robot map and demo map"
git add scripts    && git commit -m "Scripts: ROS 2 launchers (bringup, SLAM, Nav2) and map post-processing"
git add .          && git commit -m "Documentation: README, installation, demo, troubleshooting, traceability"
git remote add origin <repository_url>
git push -u origin main
```

Traceability good practice: one commit per step ("maps: add polytech_robot_edited"),
one tag per milestone (`git tag -a milestone-3.2 -m "final demo"` then `git push --tags`), and keep `CHANGELOG.md` up to date.
