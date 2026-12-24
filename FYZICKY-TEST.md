# Kontrolný zoznam – test na skutočných počítačoch

**Stav:** test na skutočných Windows počítačoch a test Mac ↔ Windows sú **zatiaľ NEVYKONANÉ**. Výsledky sú vítané.
Zatiaľ sa overilo len hranie viacerých klientov na jednom Macu (pozri `TEST-REPORT.md`).

Potrebujete: 1 Mac (hostiteľ) a aspoň 1 Windows PC (ideálne tri počítače s Windowsom), jednu spoločnú Wi-Fi alebo hotspot
(na časti A–C stačia dva počítače, na 2v2 v častiach D–F treba štyroch hráčov),
internet na stiahnutie hry a obsahu pri prvom spustení. (Hru s vypnutým internetom zatiaľ nikto neoveril.)
Pri každom bode zapíšte ✓ alebo ✗ a poznámku (napr. text chyby).

## A. Windows – inštalácia (na každom Windows PC)
- [ ] Skopírovaný `OpenRA-release-20250330-x64.exe` **alebo** `…-x64-winportable.zip`.
- [ ] Súčet súboru sedí so `SHA256SUMS.txt` **pred spustením** (PowerShell: `Get-FileHash .\OpenRA-release-20250330-x64.exe`, pri ZIP
      `Get-FileHash .\OpenRA-release-20250330-x64-winportable.zip`). Ak nesedí, **nepokračujte**.
- [ ] Inštalátor: ak SmartScreen varuje, súbor je z oficiálneho odkazu v README a súčet sedí, *More info → Run anyway* (pri inom varovaní
      nepokračujte); inštalácia dobehla. **ALEBO** ZIP rozbalený do priečinka
      (nie priamo z ZIPu) a `Dune2000.exe` sa spúšťa.
- [ ] Hra sa otvorí, v menu vľavo dole je `release-20250330`.
- [ ] Zadané meno; systémové informácie odmietnuté.

## B. Herné súbory
- [ ] **Install Content → Quick Install** dobehol (cca 25 MB) a objavilo sa hlavné menu.
- [ ] Obraz a zvuk v poriadku (menu aj hra, zvuk strieľania).
- [ ] *(voliteľné)* Originálne CD → *Manage Content → Advanced Install* pridá hudbu a videá.

## C. Pripojenie do lobby, ktoré hostí Mac
- [ ] Všetky počítače sú v tej istej Wi-Fi (alebo hotspote).
- [ ] Mac: *Multiplayer → Create*, **Advertise Online odškrtnuté**, *Create*.
- [ ] Windows PC: *Multiplayer* → hra s „Local Network“ sa objaví do ~10 s → *Join*.
- [ ] Windows Firewall sa opýtal → povolené len **Private networks**. (Zapíšte, na ktorom PC a kedy sa opýtal.)
- [ ] Ak sa hra nezobrazila: *Direct IP* → IP Macu, port `1234` → *Join* funguje.
- [ ] Ak nefunguje ani to: zapíšte sieť (domáca / hosťovská / hotspot) – možná izolácia klientov.

## D. Štvorčlenné 2v2
- [ ] V lobby sú štyria hráči (aspoň jeden Windows a Mac v tom istom zápase).
- [ ] Dvaja majú Team 1, dvaja Team 2; všetci traja pripojení majú ✓ Ready.
- [ ] Hostiteľ klikne **Start Game**; hra sa spustí na všetkých štyroch.

## E. Synchronizácia počas hry (aspoň 10 minút)
- [ ] Každý rozloží MCV (`F`) a postaví Wind Trap a Refinery.
- [ ] Hráči si vzájomne hovoria, čo vidia: rovnaký čas na hodinách, rovnaké budovy spojencov na minimape.
- [ ] Jeden z hráčov pošle jednotky na zdroj korenia / na súpera; ostatní to **vidia rovnako** (pohyb, streľba).
- [ ] Žiadne hlásenie *Out of sync* / *desync*, žiadne zamrznutie.
- [ ] Hra sa dá dokončiť (**Surrender** alebo zničenie súpera) a všetci vidia rovnaký výsledok.
- [ ] Po skončení hostiteľ spustí druhý zápas a všetci sa znova pripoja.

## F. Hotspot (voliteľné)
- [ ] Telefón ako hotspot; všetci štyria pripojení k nemu; lobby a zápas ako v C–E.

## Zápis výsledkov
Výsledky napíšte do issues na GitHube (z textu chyby najprv odstráňte mená, IP adresy, názvy sietí a cesty
k priečinkom): ktorý OS, ktorý bod zlyhal, presný text chyby,
typ siete. Dovtedy v `TEST-REPORT.md` ostáva Windows a Mac↔Windows ako **NOT TESTED**.
