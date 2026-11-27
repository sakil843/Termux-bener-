#!/data/data/com.termux/files/usr/bin/bash
pkg update -y && pkg install python -y
termux-setup-storage
python sakil_banner.py
