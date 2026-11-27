#!/usr/bin/env python3
import os
import sys
import time
import random
import datetime
import colorsys

SAVE_DIR = "/sdcard/SAKIL_Banners"
LAST_FILES = [
    os.path.join(SAVE_DIR, "last_banner.txt"),
    os.path.expanduser("~/.sakil_banner_last"),
]

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"

BORDERS = ["═", "─", "━", "▬", "◆", "★", "✦", "❖", "⬢", "⌁"]
SYMBOLS = ["⚡", "🔥", "💀", "👑", "🚀", "⭐", "🎯", "🌀", "💎", "🛡️"]

def clear():
    os.system("clear")

def rgb(hue, sat=1.0, val=1.0):
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, sat, val)
    return f"\033[38;2;{int(r * 255)};{int(g * 255)};{int(b * 255)}m"

def design_for(number):
    n = max(1, min(100, int(number)))
    hue = (n - 1) * 0.036
    return {
        "main": rgb(hue),
        "accent": rgb(hue + 0.5),
        "border": BORDERS[(n - 1) % len(BORDERS)],
        "symbol": SYMBOLS[((n - 1) // len(BORDERS)) % len(SYMBOLS)],
    }

def big_text(text):
    text = str(text).upper()
    try:
        import pyfiglet
        return pyfiglet.figlet_format(text, font="ansi_shadow")
    except Exception:
        pass
    try:
        import subprocess
        out = subprocess.run(
            ["figlet", "-f", "ANSI Shadow", text],
            capture_output=True, text=True, timeout=5,
        )
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout
    except Exception:
        pass
    line = " ".join(text)
    return f"\n{line}\n" + "=" * len(line) + "\n"

def matrix_rain(loops=15):
    clear()
    width = 60
    for _ in range(loops):
        line = "".join(random.choice("01SAKIL ") for _ in range(width))
        color = random.choice([GREEN, CYAN, DIM])
        print("\r" + color + line + RESET, end="")
        sys.stdout.flush()
        time.sleep(0.08)
    print()

def neon_title(name, number):
    d = design_for(number)
    art = big_text(name)
    for _ in range(6):
        clear()
        print("\n" * 2)
        color = d["main"] if random.random() < 0.5 else d["accent"]
        print(color + BOLD + art + RESET)
        print((d["accent"] + f"{d['symbol']} SYSTEM ACTIVATED {d['symbol']}" + RESET).center(70))
        time.sleep(0.15)

def save_last(name, number):
    data = f"{name}\n{number}\n"
    for path in LAST_FILES:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(data)
            return
        except Exception:
            continue

def load_last():
    for path in LAST_FILES:
        try:
            with open(path, encoding="utf-8") as f:
                lines = [ln.strip() for ln in f.read().splitlines() if ln.strip()]
            if len(lines) >= 2 and lines[1].isdigit() and 1 <= int(lines[1]) <= 100:
                return lines[0], int(lines[1])
        except Exception:
            continue
    return "SAKIL", 7

def show_banner(name, number, save=True):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    d = design_for(number)
    art = big_text(name)
    num_art = big_text(str(number))
    border = d["border"] * 56

    clear()
    print(d["main"] + BOLD + art + RESET)
    print(d["accent"] + border + RESET)
    print(f" {d['accent']}▸ USER   :{RESET} {BOLD}{name.upper()}{RESET}")
    print(f" {d['accent']}▸ NUMBER :{RESET} {BOLD}{number}{RESET}  {d['symbol']} {DIM}Design #{number}/100{RESET}")
    print(f" {d['accent']}▸ DATE   :{RESET} {DIM}{now}{RESET}")
    print(d["accent"] + border + RESET)
    print(d["accent"] + num_art + RESET)

    if not save:
        return

    save_last(name, number)
    try:
        os.makedirs(SAVE_DIR, exist_ok=True)
        safe = "".join(c for c in name if c.isalnum() or c in "_-") or "USER"
        fname = f"{safe}_{number}_{datetime.datetime.now().strftime('%H%M%S')}.txt"
        path = os.path.join(SAVE_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write("==============================\n")
            f.write("       SAKIL BANNER TOOL      \n")
            f.write("==============================\n")
            f.write(f" Name   : {name}\n")
            f.write(f" Number : {number}\n")
            f.write(f" Design : #{number}/100\n")
            f.write(f" Date   : {now}\n")
            f.write("==============================\n")
            f.write(art)
        print(GREEN + f"\n ✔ Saved: {path}" + RESET)
    except Exception as e:
        print(RED + f"\n ❌ File save error: {e}" + RESET)

def interactive():
    clear()
    print(CYAN + BOLD + big_text("SAKIL") + RESET)
    print(YELLOW + "\n[ SAKIL BANNER TOOL ]" + RESET)
    name = input(CYAN + " Enter Your Name: " + RESET).strip()
    if not name:
        name = "USER"
    while True:
        num = input(CYAN + " Enter Number (1-100): " + RESET).strip()
        if num.isdigit() and 1 <= int(num) <= 100:
            number = int(num)
            break
        print(RED + " ❌ Invalid! Enter 1-100." + RESET)
    matrix_rain()
    neon_title(name, number)
    show_banner(name, number)

def startup():
    name, number = load_last()
    matrix_rain(loops=4)
    show_banner(name, number, save=False)

def main():
    try:
        if "--startup" in sys.argv:
            startup()
        else:
            interactive()
    except (KeyboardInterrupt, EOFError):
        print(RED + "\n Exiting..." + RESET)
        sys.exit(0)

if __name__ == "__main__":
    main()
