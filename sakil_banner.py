#!/usr/bin/env python3
import os
import sys
import time
import random
import datetime
import colorsys
import shutil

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

FONTS = [
    ("isometric1", None),
    ("larry3d", None),
    ("3-d", None),
    ("doom", None),
    ("big", "big"),
    ("ansi_shadow", "smshadow"),
    ("small_slant", "smslant"),
]

def term_width():
    try:
        return shutil.get_terminal_size((80, 24)).columns
    except Exception:
        return 80

def clear():
    os.system("clear")

def rgb(hue, sat=1.0, val=1.0):
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, sat, val)
    return f"\033[38;2;{int(r * 255)};{int(g * 255)};{int(b * 255)}m"

def design_for(number):
    n = max(1, min(100, int(number)))
    hue = (n - 1) * 0.036
    return {
        "hue": hue,
        "main": rgb(hue),
        "accent": rgb(hue + 0.5),
        "border": BORDERS[(n - 1) % len(BORDERS)],
        "symbol": SYMBOLS[((n - 1) // len(BORDERS)) % len(SYMBOLS)],
    }

def _fit(art, limit):
    lines = [ln.rstrip() for ln in art.rstrip("\n").split("\n")]
    width = max((len(ln) for ln in lines), default=0)
    if width and width <= limit:
        return "\n".join(lines) + "\n"
    return None

def big_text(text):
    text = str(text).upper()
    limit = max(16, term_width() - 2)

    pyfiglet = None
    try:
        import pyfiglet as _pyfiglet
        pyfiglet = _pyfiglet
    except Exception:
        pass

    if pyfiglet is not None:
        for pf_font, _ in FONTS:
            try:
                fitted = _fit(pyfiglet.figlet_format(text, font=pf_font), limit)
            except Exception:
                fitted = None
            if fitted:
                return fitted

    try:
        import subprocess
        for _, fl_font in FONTS:
            if not fl_font:
                continue
            try:
                out = subprocess.run(
                    ["figlet", "-f", fl_font, text],
                    capture_output=True, text=True, timeout=5,
                )
            except Exception:
                continue
            if out.returncode == 0 and out.stdout.strip():
                fitted = _fit(out.stdout, limit)
                if fitted:
                    return fitted
    except Exception:
        pass

    line = " ".join(text)
    return f"\n{line}\n" + "=" * len(line) + "\n"

def gradient_art(art, hue_start, hue_end, offset=0.0, shine=None):
    lines = art.rstrip("\n").split("\n")
    height = max(1, len(lines) - 1)
    width = max(1, max((len(ln) for ln in lines), default=1) - 1)
    out = []
    for y, line in enumerate(lines):
        buf = []
        for x, ch in enumerate(line):
            if ch == " ":
                buf.append(" ")
                continue
            t = 0.7 * (x / width) + 0.3 * (y / height)
            hue = (hue_start + (hue_end - hue_start) * t + offset) % 1.0
            sat = 1.0
            if shine is not None:
                dist = abs(x - shine)
                if dist < 7:
                    sat = 0.15 + 0.85 * (dist / 7.0)
            buf.append(rgb(hue, sat, 1.0) + ch)
        out.append(BOLD + "".join(buf) + RESET)
    return "\n".join(out)

def art_width(art):
    return max((len(ln) for ln in art.rstrip("\n").split("\n")), default=1)

def animate_title(art, hue, frames=20, delay=0.06, label=None, symbol="⚡"):
    width = art_width(art)
    for i in range(frames):
        clear()
        print()
        shine = (i / max(1, frames - 1)) * (width + 14) - 7
        print(gradient_art(art, hue, hue + 0.45, offset=i * 0.03, shine=shine))
        if label:
            width_now = min(60, term_width())
            print((rgb(hue + 0.5) + f"{symbol} {label} {symbol}" + RESET).center(width_now))
        time.sleep(delay)

def matrix_rain(loops=15):
    clear()
    width = max(20, min(term_width() - 1, 80))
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
    animate_title(art, d["hue"], frames=24, delay=0.06, label="SYSTEM ACTIVATED", symbol=d["symbol"])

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

def brand_title(animate=True):
    art = big_text("SAKIL")
    w = min(art_width(art), max(12, term_width() - 2))
    bar = "═" * w
    if animate:
        animate_title(art, 0.50, frames=10, delay=0.05,
                      label="SAKIL BANNER TOOL · TERMUX EDITION", symbol="⚡")
    print(rgb(0.52) + BOLD + bar + RESET)
    print(gradient_art(art, 0.50, 0.92))
    print(rgb(0.80) + BOLD + bar + RESET)
    print(rgb(0.13) + BOLD + "⚡ SAKIL BANNER TOOL · TERMUX EDITION ⚡" + RESET)

def show_banner(name, number, save=True):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    d = design_for(number)
    art = big_text(name)
    num_art = big_text(str(number))
    border = d["border"] * min(56, max(20, term_width() - 2))

    clear()
    print(gradient_art(art, d["hue"], d["hue"] + 0.45))
    print(d["accent"] + border + RESET)
    print(f" {d['accent']}▸ USER   :{RESET} {BOLD}{name.upper()}{RESET}")
    print(f" {d['accent']}▸ NUMBER :{RESET} {BOLD}{number}{RESET}  {d['symbol']} {DIM}Design #{number}/100{RESET}")
    print(f" {d['accent']}▸ DATE   :{RESET} {DIM}{now}{RESET}")
    print(d["accent"] + border + RESET)
    print(gradient_art(num_art, d["hue"] + 0.45, d["hue"] + 0.9))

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
    brand_title()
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
    d = design_for(number)
    matrix_rain(loops=8)
    art = big_text(name)
    animate_title(art, d["hue"], frames=14, delay=0.05, label="SAKIL BANNER TOOL", symbol=d["symbol"])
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
