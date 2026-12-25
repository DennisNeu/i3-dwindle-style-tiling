# Installation

1. Download tile.py

2. Install dependency (I'm using pacman):
```bash
sudo pacman -S python-i3irc
```
3. Add the following line to `.config/i3/config`:
```text
exec --no-startup-id /usr/bin/python <path-to-repo>/i3-dwindle-style-tiling/tile.py
```
