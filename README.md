# SAKIL Banner Tool

Termux er jonno colorful animated ASCII banner generator.

## Features

- Matrix rain animation
- Boro gradient ASCII title — screen width onujayi auto font (phone/desktop)
- Flowing rainbow gradient + white shine sweep animation title er upor diye
- Clear block-letter font (sahoj e pora jay), long name hole auto choto font
- Name din — `SAKIL` er jaigai apnar name tai boro art hisebe asbe
- Number 1-100 — protiti number er jonno alada design (color, border, symbol)
- Banner auto save hoy `/sdcard/SAKIL_Banners/` e
- Termux open korlei banner automatically dekhabe (autostart)

## Install (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/sakil843/Termux-bener-.git
cd Termux-bener-
bash install.sh
```

## One-command install

```bash
pkg install -y git && git clone https://github.com/sakil843/Termux-bener-.git && cd Termux-bener- && bash install.sh
```

## Usage

```bash
cd ~/Termux-bener-
python sakil_banner.py
```

- Name likhun
- Number 1-100 er moddhe likhun — protiti number er alada design
- Banner save hobe `/sdcard/SAKIL_Banners/` e

## Autostart

`install.sh` nijei `~/.bashrc` te autostart line add kore dey. Notun kono Termux
session khullei matrix rain + shine sweep animation soho last deya name + number
er banner show korbe. Manual add korar dorkar nai — bar bar add korle banner
duibar chalbe.

Autostart bondho korte chaile:

```bash
sed -i '/sakil_banner\.py/d' ~/.bashrc
```

## Update (purono clone thakle)

```bash
cd ~/Termux-bener- && git pull && bash install.sh
```

## Troubleshooting

- Storage permission: `termux-setup-storage` chaliye Android dialog e **Allow** din,
  nohole banner file save hobe na (tobe tool kaj korbe).
- `pip install pyfiglet` fail korleo chinta nai — `figlet` fallback use hobe.
- Kono error asle screenshot/error text soho issue khulun.

## License

MIT
