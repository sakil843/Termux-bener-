#!/data/data/com.termux/files/usr/bin/bash
set -e

pkg update -y && pkg install python git figlet -y
termux-setup-storage
pip install --quiet pyfiglet || true

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
RC="$HOME/.bashrc"
touch "$RC"

if ! grep -qF "sakil_banner.py\" --startup" "$RC"; then
    printf '\n# SAKIL Banner autostart\n[ -t 1 ] && python "%s/sakil_banner.py" --startup\n' "$SCRIPT_DIR" >> "$RC"
fi

python "$SCRIPT_DIR/sakil_banner.py"
