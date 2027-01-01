# Installation

## PC (Windows + WSL2)
1. WSL2 + Ubuntu 22.04, then ROS 2 Humble (desktop) following https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debians.html
2. Packages:
   ```bash
   sudo apt install -y ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-cartographer-ros \
     ros-humble-turtlebot3-msgs ros-humble-dynamixel-sdk python3-colcon-common-extensions \
     python3-pil python3-numpy python3-scipy python3-yaml
   ```
3. TurtleBot3 workspace (humble branch) + `ld08_driver` in `~/turtlebot3_ws`, `colcon build --symlink-install`.
4. Network: copy `config/wsl/wslconfig.example` to `C:\Users\<user>\.wslconfig`, then in an administrator PowerShell:
   ```powershell
   Set-NetFirewallHyperVVMSetting -Name '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' -DefaultInboundAction Allow
   wsl --shutdown
   ```
5. Lidar plugged into the PC (lidar-only mapping): `usbipd list`, `usbipd bind --busid X-Y`, `usbipd attach --wsl --busid X-Y`.

## Raspberry Pi 4
1. Raspberry Pi Imager: **Ubuntu Server 22.04.5 LTS 64-bit**, hostname `turtlebot`, user `ubuntu`, SSH enabled,
   Wi-Fi of the phone hotspot (2.4 GHz, WPA2).
2. First boot, then:
   ```bash
   echo 'Acquire::ForceIPv4 "true";' | sudo tee /etc/apt/apt.conf.d/99force-ipv4
   sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
   echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
   sudo timedatectl set-ntp true      # correct clock, otherwise HTTPS certificates are rejected
   ```
3. ROS 2 Humble `ros-base`, then:
   ```bash
   sudo apt install -y ros-humble-xacro ros-humble-robot-state-publisher ros-humble-turtlebot3-msgs \
     ros-humble-dynamixel-sdk ros-humble-hls-lfcd-lds-driver libudev-dev tmux python3-rosdep
   mkdir -p ~/turtlebot3_ws/src && cd ~/turtlebot3_ws/src
   git clone -b humble https://github.com/ROBOTIS-GIT/turtlebot3.git
   git clone -b ros2-devel https://github.com/ROBOTIS-GIT/ld08_driver.git
   rm -r turtlebot3/turtlebot3_cartographer turtlebot3/turtlebot3_navigation2
   cd ~/turtlebot3_ws && rosdep install --from-paths src --ignore-src -r -y
   colcon build --symlink-install --parallel-workers 1 --event-handlers status- console_cohesion+
   ```
4. Environment (`~/.bashrc`): `ROS_DOMAIN_ID=30`, `TURTLEBOT3_MODEL=burger`, `LDS_MODEL=LDS-02`, source the workspace;
   udev rules: `sudo cp $(ros2 pkg prefix turtlebot3_bringup)/share/turtlebot3_bringup/script/99-turtlebot3-cdc.rules /etc/udev/rules.d/`.
5. OpenCR firmware:
   ```bash
   sudo dpkg --add-architecture armhf && sudo apt update && sudo apt install -y libc6:armhf
   wget https://github.com/ROBOTIS-GIT/OpenCR-Binaries/raw/master/turtlebot3/ROS2/latest/opencr_update.tar.bz2
   tar -xvf opencr_update.tar.bz2 && cd opencr_update && ./update.sh /dev/ttyACM0 burger.opencr   # -> [OK] jump_to_fw
   ```
