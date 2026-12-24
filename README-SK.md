# Dune 2000 po domácej sieti (rodinný návod)

**[English → README.md](README.md)**

Ako hrať Dune 2000 až štyria na jednej Wi-Fi alebo hotspote z telefónu, na Macu aj vo Windowse, cez
[OpenRA](https://www.openra.net/). Neoficiálny nekomerčný návod; nesúvisí s projektom OpenRA ani s vlastníkmi
značiek *Dune* / *Dune 2000*. **Hra ani herné dáta tu nie sú** – odkazy vedú priamo na oficiálne vydanie OpenRA.

## Stiahni (verzia `release-20250330`)

| Pre | Priamy odkaz |
|---|---|
| Mac (Apple Silicon aj Intel) | [OpenRA-release-20250330.dmg](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330.dmg) |
| Windows 64-bit, inštalátor | [OpenRA-release-20250330-x64.exe](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-x64.exe) |
| Windows 64-bit, bez inštalácie | [OpenRA-release-20250330-x64-winportable.zip](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-x64-winportable.zip) |
| Zdrojový kód (GPL-3.0) | [OpenRA-release-20250330-source.tar.bz2](https://github.com/OpenRA/OpenRA/releases/download/release-20250330/OpenRA-release-20250330-source.tar.bz2) |
| Návod 1 – Ako sa pripojiť (A4) | [01-Ako-sa-pripojit.pdf](https://github.com/milansmiesko/dune2000-family/releases/latest/download/01-Ako-sa-pripojit.pdf) |
| Návod 2 – Ako sa hrá (A4) | [02-Ako-sa-hrat.pdf](https://github.com/milansmiesko/dune2000-family/releases/latest/download/02-Ako-sa-hrat.pdf) |
| Kontrolné súčty | [SHA256SUMS.txt](https://github.com/milansmiesko/dune2000-family/releases/latest/download/SHA256SUMS.txt) |

Všetci musia mať **rovnakú verziu**.

**Kontrola súboru:** daj `SHA256SUMS.txt` do rovnakého priečinka ako stiahnutý súbor a otvor tam terminál.

* Mac: `shasum -a 256 -c SHA256SUMS.txt --ignore-missing` – pri tvojom súbore musí byť `OK`.
* Windows PowerShell, inštalátor: `Get-FileHash .\OpenRA-release-20250330-x64.exe`
* Windows PowerShell, bez inštalácie: `Get-FileHash .\OpenRA-release-20250330-x64-winportable.zip`
* Vo Windowse porovnaj vypísaný súčet s riadkom toho súboru v zozname.

## 1. Inštalácia (stiahnutie a Quick Install chcú internet)

* **Mac:** otvor `.dmg` a presuň **OpenRA - Dune 2000** do *Applications* (ďalšie dve hry v obraze netreba).
  Spúšťaj z *Applications*.
* **Windows:** najprv skontroluj súčet. Potom spusti inštalátor, alebo rozbaľ ZIP a spusti `Dune2000.exe`.
  Ak SmartScreen varuje, zvoľ *More info → Run anyway* len vtedy, keď je súbor z odkazu vyššie **a** súčet sedí.
  Ak nesedí alebo vidíš iné varovanie, nepokračuj.
* **Prvé spustenie:** **Quick Install** (potrebné herné súbory si hra sama stiahne zo zrkadiel OpenRA).
  Hudba a videá z pôvodného CD sa tým nestiahnu.

## 2. Hra v jednej sieti

1. Všetci na **tú istú Wi-Fi** alebo hotspot jedného telefónu. Nie „Guest“ sieť.
2. **Hostiteľ:** *Multiplayer → Create*, **odškrtni *Advertise Online***, *Create*.
3. **Ostatní:** *Multiplayer* → hra označená **Local Network** → *Join*.
4. Hru nevidíš? *Multiplayer → Direct IP* → miestna IP hostiteľa (obvykle `192.168.x.x`) a port `1234`.
   * Mac: *Nastavenia systému → Wi-Fi → Podrobnosti*. Windows: *Nastavenia → Sieť a internet → Wi-Fi → Vlastnosti*.
5. **2v2:** dvaja *Team 1*, dvaja *Team 2*, pripojení hráči zaškrtnú *Ready*, hostiteľ klikne *Start Game*.
   Proti počítaču: ľudia *Team 1*, do voľných slotov dá hostiteľ počítač (*Omnius / Vidious / Gladius*) v *Team 2*.

**Firewall:** povoľ hru len pre **súkromné siete**. Firewall nevypínaj a na routeri nepresmerúvaj porty – hrá sa
iba po domácej sieti.

## 3. Keď niečo nejde

* **„Incompatible version“** – niekto má inú verziu.
* **Nefunguje ani Direct IP** – router môže mať zapnutú izoláciu klientov (AP isolation); skús inú sieť alebo hotspot.

## Čo je overené

Na jednom Macu (Apple Silicon): spustenie, Quick Install a 2v2 so štyrmi klientmi. **Neotestované:** Windows,
druhý skutočný počítač, hotspot, Mac ↔ Windows a hra s vypnutým internetom. Pozri [TEST-REPORT.md](TEST-REPORT.md) a
[FYZICKY-TEST.md](FYZICKY-TEST.md).

Licencie: [NOTICE.md](NOTICE.md).
