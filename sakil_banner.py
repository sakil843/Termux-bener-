#!/usr/bin/env python3
import os
import sys
import time
import random
import datetime

# ---------- Colors ----------
class C:
    RED     = '\033[91m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    BLUE    = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN    = '\033[96m'
    WHITE   = '\033[97m'
    BOLD    = '\033[1m'
    DIM     = '\033[2m'
    RESET   = '\033[0m'

COLORS = [C.RED, C.GREEN, C.YELLOW, C.BLUE, C.MAGENTA, C.CYAN, C.WHITE]
SAVE_DIR = "/sdcard/SAKIL_Banners"

def clear():
    os.system('clear')

# ---------- Big Title ----------
BIG_SAKIL = r"""
███████╗ █████╗ ██╗  ██╗██╗██╗
██╔════╝██╔══██╗██║ ██╔╝██║██║
███████╗███████║█████╔╝ ██║██║
╚════██║██╔══██║██╔═██╗ ██║██║
███████║██║  ██║██║  ██╗██║███████╗
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚══════╝
"""

# ---------- Animation 1: Matrix Rain ----------
def matrix_rain():
    clear()
    width = 60
    for _ in range(15):
        line = ""
        for _ in range(width):
            line += random.choice("01SAKIL ")
        color = random.choice([C.GREEN, C.CYAN, C.DIM])
        print("\r" + color + line + C.RESET, end="")
        sys.stdout.flush()
        time.sleep(0.08)

# ---------- Animation 2: Neon Glow Title ----------
def neon_title():
    clear()
    print("\n" * 3)
    for _ in range(6):
        clear()
        print("\n" * 3)
        c1 = random.choice([C.RED, C.MAGENTA, C.BLUE, C.CYAN])
        print(c1 + C.BOLD + BIG_SAKIL + C.RESET)
        print((C.YELLOW + "        ⚡ SYSTEM ACTIVATED ⚡" + C.RESET).center(70))
        time.sleep(0.15)

# ---------- Show Main Banner ----------
def show_banner(name, number):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    clear()
    print(C.CYAN + C.BOLD + BIG_SAKIL + C.RESET)
    print(C.YELLOW + "═" * 56 + C.RESET)
    print(f" {C.GREEN}▸ USER   :{C.RESET} {C.WHITE}{C.BOLD}{name.upper()}{C.RESET}")
    print(f" {C.GREEN}▸ NUMBER :{C.RESET} {C.MAGENTA}{C.BOLD}{number}{C.RESET}")
    print(f" {C.GREEN}▸ DATE   :{C.RESET} {C.DIM}{now}{C.RESET}")
    print(C.YELLOW + "═" * 56 + C.RESET)

    try:
        if not os.path.exists(SAVE_DIR):
            os.makedirs(SAVE_DIR)
        fname = f"{name}_{number}_{datetime.datetime.now().strftime('%H%M%S')}.txt"
        path = os.path.join(SAVE_DIR, fname)

        with open(path, "w", encoding="utf-8") as f:
            f.write("==============================\n")
            f.write("       SAKIL BANNER TOOL      \n")
            f.write("==============================\n")
            f.write(f" Name   : {name}\n")
            f.write(f" Number : {number}\n")
            f.write(f" Date   : {now}\n")
            f.write("==============================\n")
        print(C.GREEN + f"\n ✔ Saved to: /sdcard/SAKIL_Banners/{fname}" + C.RESET)
    except Exception as e:
        print(C.RED + f"\n ❌ File save error: {e}" + C.RESET)

# ---------- Main Logic ----------
def main():
    try:
        matrix_rain()
        neon_title()

        print(C.YELLOW + "\n[ SYSTEM READY ]" + C.RESET)
        name = input(C.CYAN + " Enter Your Name: " + C.RESET).strip()
        if not name:
            name = "USER"

        while True:
            num = input(C.CYAN + " Enter Number (1-100): " + C.RESET).strip()
            if num.isdigit() and 1 <= int(num) <= 100:
                number = int(num)
                break
            else:
                print(C.RED + " ❌ Invalid! Enter 1-100." + C.RESET)

        show_banner(name, number)

    except KeyboardInterrupt:
        print(C.RED + "\n Exiting..." + C.RESET)
        sys.exit(0)

if __name__ == "__main__":
    main()
