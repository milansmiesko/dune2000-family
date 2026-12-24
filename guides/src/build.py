#!/usr/bin/env python3
"""Build the two A4 guides (Slovak). All drawings are original inline SVG: no game artwork.

Usage: python3 build.py FONT_DIR   (folder with FreeSans.ttf and FreeSansBold.ttf)
Needs Google Chrome. Writes ../01-Ako-sa-pripojit.pdf and ../02-Ako-sa-hrat.pdf.
SPDX-License-Identifier: GPL-3.0-or-later
"""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

INK, RED, SAND, ORANGE, PAPER = "#33231a", "#c8321f", "#f3e3bf", "#e8943a", "#fcf5e4"


def svg(w, h, body, height=None):
    size = f'style="height:{height}mm"' if height else 'style="width:100%"'
    return (f'<svg viewBox="0 0 {w} {h}" {size} font-family="G" fill="{INK}">'
            f'{body}</svg>')


def text(x, y, s, size=11, bold=False, anchor="middle", fill=INK):
    weight = 700 if bold else 400
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}">{s}</text>')


def rect(x, y, w, h, fill=PAPER, stroke=INK, sw=2, r=5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def dot(x, y, n, r=10):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}"/>'
            + text(x, y + r * 0.38, n, r * 1.15, True, fill="#fff"))


def arrow(x1, y1, x2, y2, color=RED, sw=3):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2)] + [(x2 - 9 * math.cos(a + d), y2 - 9 * math.sin(a + d)) for d in (0.5, -0.5)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 5 * math.cos(a):.1f}" y2="{y2 - 5 * math.sin(a):.1f}" '
            f'stroke="{color}" stroke-width="{sw}"/><polygon points="{pts}" fill="{color}"/>')


def button(x, y, w, label, hot=False):
    return (rect(x, y, w, 24, ORANGE if hot else "#d9c7a0", RED if hot else INK, 2.5 if hot else 1.5)
            + text(x + w / 2, y + 16, label, 11, True))


def laptop(x, y, label, sub=""):
    return (rect(x, y, 56, 36, ORANGE, INK, 4, 3)
            + f'<path d="M{x - 8} {y + 41}h72l-4 5h-64z" fill="{INK}"/>'
            + text(x + 28, y + 60, label, 11, True)
            + (text(x + 28, y + 72, sub, 9) if sub else ""))


def key(k):
    return f"<kbd>{k}</kbd>"


def card(title, body, num=None):
    badge = f'<b class="num">{num}</b>' if num else ""
    return f'<section><h2>{badge}{title}</h2>{body}</section>'


def page(title, subtitle, left, right, wide, footer, font_dir):
    hero = svg(200, 70,
               '<circle cx="160" cy="24" r="14" fill="#f4b45a"/>'
               '<path d="M0 70C45 30 80 30 120 55S175 40 200 34V70Z" fill="#8a4a20"/>'
               '<path d="M20 70C70 48 105 46 140 64S185 58 200 54V70Z" fill="#d8862f"/>', 21)
    return f"""<!doctype html><html lang="sk"><meta charset="utf-8"><title>{title}</title><style>
@font-face{{font-family:G;src:url("{(font_dir / 'FreeSans.ttf').as_uri()}")}}
@font-face{{font-family:G;font-weight:700;src:url("{(font_dir / 'FreeSansBold.ttf').as_uri()}")}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact}}
body{{width:210mm;height:297mm;overflow:hidden;background:{SAND};color:{INK};font:9.6pt/1.3 G;
display:flex;flex-direction:column}}
header{{background:{INK};color:#fff;height:28mm;padding:5mm 9mm;display:flex;justify-content:space-between;
align-items:flex-end;border-bottom:2mm solid {RED}}}
h1{{font-size:25pt;line-height:1.1}} header p{{color:{SAND};padding-bottom:1mm}}
header svg{{margin:0 -9mm -5mm 0}}
main{{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:3mm;padding:3mm 7mm;align-content:space-between}}
section{{background:{PAPER};border:.4mm solid #9a7348;border-radius:3mm;padding:2.2mm 4mm}}
.col{{display:flex;flex-direction:column;gap:3mm;justify-content:space-between}}
.wide{{grid-column:1/-1}}
h2{{font-size:12.5pt;margin-bottom:1mm}} .num{{display:inline-block;width:7mm;height:7mm;border-radius:50%;
background:{RED};color:#fff;text-align:center;line-height:7mm;margin-right:2mm;font-size:12pt}}
p{{margin:.8mm 0}} ol{{padding-left:5mm}} small{{font-size:8.5pt;display:block}}
kbd{{display:inline-block;font:700 9pt G;border:.35mm solid {INK};border-bottom-width:.8mm;border-radius:1mm;
padding:0 1.6mm;background:#fff}}
code{{font-size:8pt;font-weight:700}}
footer{{margin:0 7mm 3mm;background:{INK};color:#fff;border-radius:3mm;padding:3mm 5mm}}
footer b{{color:#f4b45a}} .legal{{font-size:6.5pt;text-align:center;padding-bottom:2mm}}
</style><header><div><h1>{title}</h1><p>{subtitle}</p></div>{hero}</header>
<main><div class="col">{left}</div><div class="col">{right}</div>{wide}</main>
<footer>{footer}</footer>
<p class="legal">Neoficiálny návod, nesúvisí s vlastníkmi značiek Dune / Dune 2000 ani s projektom OpenRA.
Kresby sú vlastné, zjednodušené – obrazovka hry vyzerá inak. GPL-3.0-or-later.</p></html>"""


def guide_join(font_dir):
    files = svg(300, 112,
                rect(2, 2, 140, 108) + rect(158, 2, 140, 108)
                + rect(52, 14, 40, 26, ORANGE, INK, 3) + f'<path d="M44 45h56l-3 4h-50z"/>'
                + text(72, 68, "Mac", 15, True)
                + text(72, 84, "OpenRA-release-", 10.5, True) + text(72, 96, "20250330.dmg", 10.5, True)
                + rect(208, 14, 40, 32, ORANGE, INK, 3)
                + f'<path d="M228 14v32M208 30h40" stroke="{INK}" stroke-width="3"/>'
                + text(228, 68, "Windows 64-bit", 13, True)
                + text(228, 84, "OpenRA-release-", 10.5, True) + text(228, 96, "20250330-x64.exe", 10.5, True))
    s1 = files + ("<p>Odkazy na stiahnutie: <b>github.com/milansmiesko/dune2000-family</b></p>"
                  "<small>Bez inštalácie (Windows): <b>…-x64-winportable.zip</b>. "
                  "Všetci musia mať rovnakú verziu <b>20250330</b>.</small>")
    install = svg(300, 74,
                  rect(4, 8, 58, 58) + text(33, 34, "Dune", 11, True) + text(33, 48, "2000", 11, True)
                  + arrow(70, 37, 118, 37) + rect(124, 14, 76, 48, ORANGE) + text(162, 42, "Applications", 11, True)
                  + button(212, 26, 84, "Quick Install", True))
    s2 = ("<p><b>Mac:</b> otvor .dmg a presuň iba <b>OpenRA - Dune 2000</b> do Applications.</p>"
          "<p><b>Windows:</b> <b>najprv</b> over kontrolný súčet (návod na webe). Nesedí? <b>Nespúšťaj.</b> "
          "Sedí? Spusti .exe (alebo rozbaľ ZIP a spusti <b>Dune2000.exe</b>). SmartScreen: <i>More info → Run anyway</i> "
          "<b>len</b> ak je súbor z oficiálneho odkazu a súčet sedí. Iné varovanie? Skonči.</p>" + install
          + "<small>Pri prvom spustení klikni <b>Quick Install</b> (treba internet).</small>")
    wifi = "".join(f'<path d="M{150 - r} {95 - r * .7}Q150 {95 - r * 1.7} {150 + r} {95 - r * .7}" fill="none" '
                   f'stroke="{INK}" stroke-width="5"/>' for r in (14, 27, 40))
    lines = "".join(f'<line x1="150" y1="92" x2="{x}" y2="{y}" stroke="{RED}" stroke-width="2.5" '
                    f'stroke-dasharray="6 5"/>' for x, y in ((62, 42), (238, 42), (62, 142), (238, 142)))
    s3 = svg(300, 196, lines + wifi + f'<circle cx="150" cy="94" r="7" fill="{RED}"/>'
             + laptop(30, 8, "Hostiteľ", "Mac / Windows") + laptop(214, 8, "Hráč 2")
             + laptop(30, 120, "Hráč 3") + laptop(214, 120, "Hráč 4")
             + text(150, 122, "tá istá Wi-Fi", 13, True) + text(150, 136, "doma alebo hotspot", 10)) + (
        "<small>Stiahnutie a Quick Install chcú internet. Hra ide po Wi-Fi (bez internetu sme ju neoverili). Nie „Guest“.</small>")
    create = svg(300, 138,
                 rect(2, 2, 296, 134, "#efe0bb") + text(150, 20, "Create Server", 12, True)
                 + text(20, 46, "Port:", 11, anchor="start") + rect(54, 32, 60, 21) + text(84, 47, "1234")
                 + rect(20, 70, 18, 18, "#fff", RED, 3) + text(46, 84, "Advertise Online", 11, anchor="start")
                 + dot(154, 79, "1") + text(170, 83, "prázdne!", 11, True, "start", RED)
                 + button(105, 102, 90, "Create", True) + dot(212, 114, "2"))
    s4 = "<p>V menu klikni <b>Multiplayer → Create</b>.</p>" + create + (
        "<small><b>1</b> odškrtni <i>Advertise Online</i> · <b>2</b> klikni <i>Create</i></small>")
    join = svg(300, 148,
               rect(2, 2, 296, 58, "#efe0bb") + text(14, 20, "Local Network", 10, True, "start", RED)
               + rect(10, 28, 190, 24, ORANGE, RED, 2.5) + text(18, 44, "hra hostiteľa  ·  Waiting", 10.5, anchor="start")
               + button(214, 28, 74, "Join", True)
               + text(150, 80, "Nevidíš hru?  Direct IP:", 12, True)
               + rect(2, 90, 296, 56, "#efe0bb") + rect(12, 104, 150, 24, "#fff", RED, 2.5)
               + text(87, 120, "192.168.1.25 (príklad)", 10.5) + rect(170, 104, 48, 24, "#fff", RED, 2.5)
               + text(194, 120, "1234") + button(228, 104, 62, "Join", True))
    s5 = "<p><b>Multiplayer</b> → klikni na hru v <b>Local Network</b> → <b>Join</b>.</p>" + join + (
        "<small>IP hostiteľa – Mac: Nastavenia → Wi-Fi → Podrobnosti. "
        "Windows: Nastavenia → Sieť → Wi-Fi → Vlastnosti.</small>")
    rows = "".join(
        rect(2, 26 + i * 24, 296, 20, "#efe0bb", "#9a7348", 1) + text(12, 40 + i * 24, "Hostiteľ" if i == 0 else f"Hráč {i + 1}", 11, anchor="start")
        + rect(150, 28 + i * 24, 30, 16) + text(165, 40 + i * 24, t, 11, True)
        + ((rect(240, 28 + i * 24, 16, 16, "#fff")
            + f'<path d="M243 {36 + i * 24}l4 4 7-9" fill="none" stroke="{RED}" stroke-width="3"/>') if i else "")
        for i, t in enumerate("1122"))
    lobby = svg(300, 158, text(12, 17, "Hráč", 11, True, "start") + text(165, 17, "Team", 11, True)
                + text(248, 17, "Ready", 11, True) + dot(196, 12, "1") + dot(282, 12, "2")
                + rows + button(95, 128, 110, "Start Game", True) + dot(222, 140, "3"))
    s6 = lobby + ("<small><b>1</b> dvaja Team 1, dvaja Team 2 · <b>2</b> ostatní zaškrtnú Ready · "
                  "<b>3</b> hostiteľ spustí hru. Mapu mení cez <i>Change Map</i>.</small>")
    footer = ("<b>Nejde to?</b> ① Všetci v tej istej Wi-Fi (nie Guest). ② Skús <b>Direct IP</b>. "
              "③ Windows Firewall: povoľ len <b>Private networks</b>, nevypínaj ho. "
              "④ „Incompatible version“ = niekto má inú verziu.")
    left = card("Stiahni hru", s1, 1) + card("Všetci na tú istú Wi-Fi", s3, 3) + card("Ostatní: Join", s5, 5)
    right = card("Nainštaluj a spusti", s2, 2) + card("Hostiteľ: Create", s4, 4) + card("Nastav 2v2 a štartuj", s6, 6)
    return page("DUNE 2000 · Ako sa pripojiť", "Hra v jednej Wi-Fi · 4 hráči · Mac a Windows",
                left, right, "", footer, font_dir)


def guide_play(font_dir):
    def yard(x, y):
        return rect(x, y, 62, 46, "#b9a07a", INK, 3) + rect(x + 10, y + 10, 26, 26, "#8a745a") + rect(x + 42, y + 14, 12, 22, ORANGE)

    def truck(x, y, fill=ORANGE):
        return (rect(x, y, 34, 20, fill, INK, 2.5) + rect(x + 34, y + 5, 12, 15, fill, INK, 2.5)
                + "".join(f'<circle cx="{x + c}" cy="{y + 22}" r="5"/>' for c in (8, 26, 40)))

    goal = ("<p><b>Zničiť všetky budovy a jednotky súpera.</b> Vyhráva tím, ktorému zostane "
            "aspoň jeden hráč.</p><p>Začínaš s vozidlom <b>MCV</b> a 5000 $.</p>")
    base = svg(300, 80, truck(30, 30) + dot(22, 22, "1") + arrow(100, 42, 176, 42)
               + text(138, 34, "F", 16, True) + yard(200, 18) + dot(194, 16, "2"), 17) + (
        f"<p><b>1</b> Klikni na MCV. <b>2</b> Stlač {key('F')} – rozloží sa na <b>Construction Yard</b>.</p>")
    spice = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ORANGE}"/>' for x, y, r in
                    ((30, 60, 14), (50, 50, 11), (52, 70, 12), (68, 62, 9), (28, 40, 8)))
    money = svg(300, 106, spice + text(46, 100, "korenie", 11, True) + truck(112, 46) + text(135, 100, "Harvester", 11, True)
                + rect(220, 34, 66, 46, "#b9a07a", INK, 3) + rect(230, 18, 14, 18, "#8a745a") + rect(254, 24, 22, 12, "#8a745a")
                + text(253, 64, "$", 24, True) + text(253, 100, "Refinery", 11, True)
                + arrow(82, 56, 108, 56) + arrow(166, 56, 214, 56), 24) + (
        "<p>Harvester zbiera korenie a vozí ho do <b>Spice Refinery</b>. Za každú dodávku pribudnú peniaze. "
        "Prvý Harvester dostaneš s Refinery zadarmo.</p>")
    units = ("<p>Postav <b>Barracks</b> → záložka pechoty → klikni na jednotku.</p>"
             f"<p><b>Light Infantry</b> {key('F1')} stojí 50 $, každý klik = ďalší vojak. "
             "<b>Light Factory</b> vyrába vozidlá.</p>")

    def house(y, color, letter, name, note):
        return (f'<circle cx="18" cy="{y}" r="13" fill="{color}"/>' + text(18, y + 5, letter, 14, True, fill="#fff")
                + text(40, y - 1, name, 12, True, "start") + text(40, y + 12, note, 10.5, anchor="start"))

    houses = svg(300, 108, house(18, "#2b5fa8", "A", "Atreides", "vyvážené tanky")
                 + house(54, "#a8332b", "H", "Harkonnen", "odolnejšie, ale pomalšie tanky")
                 + house(90, "#3c7a46", "O", "Ordos", "rýchlejšie, ale krehkejšie tanky"), 27) + (
        "<small>Dom si vyberáš v lobby (Faction). Základ hry je rovnaký.</small>")

    def item(y, name, k, price, what):
        return (f"<p><b>{name}</b> {key(k)} {price} $ – {what}</p>")

    build = ("<p>Vpravo v hre je stavebné menu. Hore sú peniaze <b>$</b> a energia.</p>"
             + item(0, "Wind Trap", "F2", 225, "energia")
             + item(0, "Spice Refinery", "F3", 1500, "sem vozí korenie")
             + item(0, "Barracks", "F5", 225, "pechota")
             + item(0, "Light Factory", "F6", 500, "vozidlá")
             + svg(300, 62, button(2, 16, 64, "ikona") + arrow(70, 28, 90, 28) + button(94, 16, 64, "READY", True)
                   + arrow(162, 28, 182, 28) + rect(188, 6, 46, 44, "#f4c21a") + rect(238, 6, 46, 44, "#d4503c")
                   + text(211, 60, "dá sa", 9.5, True) + text(261, 60, "nedá sa", 9.5, True), 13)
             + "<small>Klikni na ikonu, počkaj na <b>READY</b>, klikni znova a polož budovu vedľa základne.</small>")
    bolt = ('<path d="M46 6L20 46h17l-7 30 30-44H42z" fill="#f4b41a" stroke="#33231a" stroke-width="2.5"/>')
    power = svg(300, 80, bolt + text(84, 30, "Wind Trap vyrába +200", 13, True, "start")
                + text(84, 50, "Refinery spotrebuje −75", 12, anchor="start")
                + text(84, 70, "Málo energie? Ďalší Wind Trap.", 12, anchor="start"), 19)
    start = (f"<ol><li>{key('F')} – rozlož MCV</li><li><b>Wind Trap</b></li>"
             "<li><b>Spice Refinery</b> (Harvester príde sám)</li><li><b>Barracks</b> + prvé jednotky</li>"
             "<li>druhý Wind Trap, potom <b>Light Factory</b></li>"
             f"<li>armáda spolu: {key('Q')} → pravý klik na nepriateľa</li></ol>")
    controls = ('<section class="wide"><h2>Ovládanie</h2><div style="display:grid;grid-template-columns:1fr 1fr;gap:0 6mm">'
                "<p><b>Ľavý klik</b> / ťahanie rámika – vyber</p>"
                f"<p>{key('A')} + klik – útok cestou</p>"
                "<p><b>Pravý klik</b> na zem / nepriateľa – presun / útok</p>"
                f"<p>{key('S')} stop · {key('D')} stráž</p>"
                f"<p>{key('Q')} vyber všetky bojové jednotky</p>"
                f"<p>{key('Z')} predaj · {key('C')} oprava (potom klik na budovu)</p>"
                f"<p>{key('H')} skok na základňu · {key('← ↑ ↓ →')} posun mapy</p>"
                f"<p>{key('Ctrl')}+{key('1')}…{key('9')} ulož skupinu · {key('1')}…{key('9')} vyber</p>"
                "</div></section>")
    footer = ("<b>Ako vyhrať:</b> najprv peniaze (Refinery + Harvester), potom armáda. "
              f"<b>Chráň Harvestery</b> a útoč v skupine. <b>Koniec:</b> {key('<span style=color:#33231a>Esc</span>')} → Surrender.")
    left = card("Cieľ hry", goal) + card("Postav základňu", base) + card("Korenie = peniaze", money) + card("Vyrábaj jednotky", units)
    right = card("Tri domy", houses) + card("Stavaj z menu", build) + card("Energia", power) + card("Odporúčaný začiatok", start)
    return page("DUNE 2000 · Ako sa hrá", "Postav základňu · zbieraj korenie · zniči súpera",
                left, right, controls, footer, font_dir)


def main():
    font_dir = pathlib.Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        for name, make in (("01-Ako-sa-pripojit", guide_join), ("02-Ako-sa-hrat", guide_play)):
            html = pathlib.Path(tmp) / f"{name}.html"
            html.write_text(make(font_dir), encoding="utf-8")
            subprocess.run([CHROME, "--headless", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                            "--no-pdf-header-footer", "--allow-file-access-from-files",
                            f"--print-to-pdf={HERE.parent / (name + '.pdf')}", html.as_uri()],
                           check=True, capture_output=True, timeout=90)


if __name__ == "__main__":
    main()
