#!/data/data/com.termux/files/usr/bin/bash

echo "[*] SAKIL Banner Tool install hocche..."

pkg update -y || true
pkg install -y python git figlet || {
    echo "[!] pkg install fail holo. Internet connection check kore abar try korun."
    exit 1
}

if command -v termux-setup-storage >/dev/null 2>&1; then
    termux-setup-storage
fi

pip install --quiet pyfiglet 2>/dev/null || true

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
RC="$HOME/.bashrc"
touch "$RC"

if ! grep -qE 'sakil_banner\.py.*--startup' "$RC"; then
    printf '\n# SAKIL Banner autostart\n[ -t 1 ] && python "%s/sakil_banner.py" --startup\n' "$SCRIPT_DIR" >> "$RC"
    echo "[+] Autostart add kora holo (~/.bashrc)"
else
    echo "[=] Autostart already set ache"
fi

echo "[*] Setup complete! Ekhon banner chalu hocche..."
python "$SCRIPT_DIR/sakil_banner.py"
