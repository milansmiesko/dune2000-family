# Dune 2000 LAN family guide

**[Slovensky → README-SK.md](README-SK.md)**

How to play Dune 2000 with up to four people on one Wi-Fi network or phone hotspot, on Mac and Windows, using
[OpenRA](https://www.openra.net/) (the open-source engine). Includes two printable one-page picture guides in Slovak.

This is an unofficial, non-commercial community guide. It is not affiliated with or endorsed by the OpenRA project or
by the owners of *Dune* / *Dune 2000*. **This repository does not host the game or any game data**: the download links
below go straight to OpenRA's official release.

## Download (OpenRA `release-20250330`)

| For | Direct download |
|---|---|
| Mac (Apple Silicon and Intel) | [OpenRA-release-20250330.dmg](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330.dmg) |
| Windows 64-bit, installer | [OpenRA-release-20250330-x64.exe](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-x64.exe) |
| Windows 64-bit, portable | [OpenRA-release-20250330-x64-winportable.zip](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-x64-winportable.zip) |
| Source code (GPL-3.0) | [OpenRA-release-20250330-source.tar.bz2](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-source.tar.bz2) |
| Guide 1: how to connect (A4, Slovak) | [01-Ako-sa-pripojit.pdf](https://github.com/milansmiesko/dune2000-family/releases/latest/download/01-Ako-sa-pripojit.pdf) |
| Guide 2: how to play (A4, Slovak) | [02-Ako-sa-hrat.pdf](https://github.com/milansmiesko/dune2000-family/releases/latest/download/02-Ako-sa-hrat.pdf) |
| Checksums | [SHA256SUMS.txt](https://github.com/milansmiesko/dune2000-family/releases/latest/download/SHA256SUMS.txt) |

Everyone must use the **same version**. A newer OpenRA release works only if all players install it, and the
instructions here were checked against `release-20250330` only.

### Check your download

Put `SHA256SUMS.txt` in the same folder as the download and open the terminal there. Your file must be reported
`OK` (on Windows, compare the printed hash with the line for that file):

```
shasum -a 256 -c SHA256SUMS.txt --ignore-missing      # macOS / Linux
Get-FileHash .\OpenRA-release-20250330-x64.exe                  # Windows PowerShell, installer
Get-FileHash .\OpenRA-release-20250330-x64-winportable.zip      # Windows PowerShell, portable
```

## Install

* **Mac:** open the `.dmg` and drag **OpenRA - Dune 2000** to *Applications* (the disk image also holds two other
  OpenRA games you do not need). Start it from *Applications*.
* **Windows:** first check the checksum (above). Then run the installer, or unzip the portable package and run
  `Dune2000.exe`. SmartScreen may warn about the unsigned file. Choose *More info → Run anyway* only if the file came
  from the link above **and** its checksum matches. If it does not match, or you see a different warning, stop.
* **First start:** click **Quick Install**. Downloading the game and this step need internet. The game itself downloads the content it needs
  from OpenRA's mirrors; that content belongs to its copyright owners.

## LAN multiplayer

1. Put all computers on the **same Wi-Fi** or one phone hotspot. Do not use a guest network.
2. **Host:** *Multiplayer → Create*, **untick *Advertise Online***, then *Create*.
3. **Others:** *Multiplayer*, pick the game marked **Local Network**, then *Join*.
4. Not listed? *Multiplayer → Direct IP*, enter the host's local IP address (usually `192.168.x.x`) and port `1234`.
   The host finds it under *System Settings → Wi-Fi → Details* (Mac) or *Settings → Network & internet → Wi-Fi →
   Properties* (Windows, IPv4 address) and tells the others. Hotspots may use another range.
5. **2v2:** two players set *Team 1*, two set *Team 2*, the joined players tick *Ready*, the host clicks *Start Game*.

**Firewall:** if asked, allow the game on **private** networks only. Do not turn the firewall off and do not forward
ports on your router: this setup is for LAN play only.

**Troubleshooting:** "Incompatible version" means someone runs another release. If Direct IP fails too, the router may
have client isolation (AP isolation) on; try another network or a phone hotspot.

## What has been tested

| | Status |
|---|---|
| Mac app (Apple Silicon): signature, launch, Quick Install, menus | Verified |
| Lobby with four game clients, 2v2 match, **all on one Mac** | Verified |
| Real second computer on the same Wi-Fi, phone hotspot | **Not yet tested** |
| Windows: install, launch, Quick Install, firewall prompt | **Not yet tested** |
| Mac ↔ Windows match | **Not yet tested** |
| LAN play with the internet switched off | **Not yet tested** |

Details: [TEST-REPORT.md](TEST-REPORT.md). Checklist for testing on real computers (Slovak):
[FYZICKY-TEST.md](FYZICKY-TEST.md). Reports are welcome in the issues.

## Licence

The text, drawings and guide build script in this repository are [GPL-3.0-or-later](LICENSE). OpenRA and the game
content are not part of this repository; see [NOTICE.md](NOTICE.md).
