# SAKIL Banner Tool

Termux er jonno colorful animated banner generator.

## Features

- Matrix rain animation
- Neon glowing title — apnar deya name ta-i boro ASCII art hisebe asbe (SAKIL er jaigai)
- Number 1-100 — protiti number er jonno alada design (color, border, symbol)
- Auto save banner to `/sdcard/SAKIL_Banners`
- Termux open korlei banner automatically dekhabe (autostart)

## Install (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python git figlet -y
termux-setup-storage
pip install pyfiglet
git clone https://github.com/sakil843/Termux-bener-.git
cd Termux-bener-
bash install.sh
```

## One-command install

```bash
git clone https://github.com/sakil843/Termux-bener-.git && cd Termux-bener- && bash install.sh
```

## Autostart

`install.sh` nijei `~/.bashrc` te autostart line add kore dey. Tarpor notun kono
Termux session khullei last deya name + number diye banner show korbe.

Manual add korte chaile:

```bash
echo 'python ~/Termux-bener-/sakil_banner.py --startup' >> ~/.bashrc
```

Autostart bondho korte chaile `~/.bashrc` theke `sakil_banner.py` line ta muiye din.

## Run manually

```bash
cd ~/Termux-bener- && python sakil_banner.py
```

## Update (purono clone thakle)

```bash
cd ~/Termux-bener- && git pull && bash install.sh
```

## Note

- `termux-setup-storage` e storage permission allow korte hobe, nohole banner save hobe na.
