# uplug_threadit
A peer to peer messaging app written with the help of [p2p_uplug library](https://github.com/shan-devx/p2p_uplug) , customtkinter and vlclib.

<img width="1360" height="748" alt="image" src="https://github.com/user-attachments/assets/e66eb521-a585-4f8e-97c0-f85442bbc895" />
<img width="1360" height="745" alt="image" src="https://github.com/user-attachments/assets/da228644-4696-4412-9f05-562a2aa1afa0" />


# Supported platforms
- Linux

# Dependencies
- tk (`sudo pacman -S tk`)
- python v3
- vlc (`sudo pacman -S vlc vlc-plugin-ffmpeg`)
- python-vlc (`pip install python-vlc`)
- customtkinter (`pip install customtkinter`)
- libsodium runtime library (libsodium.so.26) (`sudo pacman -S libsodium`)
- p2p_uplug library

***Runtime dependences***
(required for running tarball executable)
- libsodium runtime library (libsodium.so.26) (`sudo pacman -S libsodium`)

# Installing and running on linux
```bash
git clone https://github.com/shan-devx/uplug_threadit.git
cd uplug_threadit

# setting up python environment
python -m venv .venv
source .venv/bin/activate
pip install python-vlc
pip install customtkinter

# p2p_uplug library
git clone https://github.com/shan-devx/p2p_uplug.git
cd p2p_uplug
pip install .

# runing
cd ..
python main.py
```

# Testing on linux
1. **Run demo.sh**
```bash
./demo.sh
```
2. **Make 2 folders and open them in 2 terminals**
```bash
mkdir folder1
mkdir folder2
```
3. **Run peers on network namespaces(configured by demo.sh)**
- folder1
```bash
sudo ip netns exec peer1 runuser -u <your username> ../.venv/bin/python ../main.py
```
- folder2
```bash
sudo ip netns exec peer2 runuser -u <your username> ../.venv/bin/python ../main.py
```

4. **Remove virtual ip addresses**
```bash
sudo ip netns del peer1
sudo ip netns del peer2
```

# Notes
- you need to click on the large white block it is vlc instance which can play video or audio (and somehow images too)

## Firewall
- Allow LAN ports through firewall
```bash
sudo firewall-cmd --add-port=60007/udp # introducer port
sudo firewall-cmd --add-port=60009/tcp # pipe port (for sending payload)
```
- or whatever firewall you are using
