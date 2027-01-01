#!/usr/bin/env python3
"""Pflege des Projekt-Dashboards, ohne die 185-KB-Datei zu lesen (spart sehr viele Tokens).

Aufruf aus dem Hauptordner des Repos, vorher `git pull`:
  python3 _dashboard/pflege.py zeigen                      Kurzstand: Stand, Verlauf, Termine, Aufgaben
  python3 _dashboard/pflege.py finden "Text" [Zeichen]     Fundstellen mit Zeilennummer und Umgebung
  python3 _dashboard/pflege.py ersetzen "alt" "neu"        genau eine Fundstelle ersetzen
  python3 _dashboard/pflege.py ereignis "21.12. – Titel" "Punkt 1" "Punkt 2" …
        neues Ereignis oben; das vierte wandert zu den älteren, Zähler und Kürzen gehen von selbst
  python3 _dashboard/pflege.py termin-neu "Datum" "Titel" "Erklärung" "vor-diesem-Text"
  python3 _dashboard/pflege.py termin-ok "Text aus dem Termin" "kurzes Ergebnis"
  python3 _dashboard/pflege.py termin-weg "Text aus dem Termin"
  python3 _dashboard/pflege.py aufgabe-neu kennung "Datum: Aufgabe" "Erklärung" [vor-kennung]
  python3 _dashboard/pflege.py aufgabe-weg kennung
  python3 _dashboard/pflege.py entscheidung "21.12.: Titel" "Erklärung"
  python3 _dashboard/pflege.py pruefen                     Aufbau, Zähler und JavaScript prüfen

Texte dürfen einfaches HTML enthalten (<b>, <a>, <code>), außer bei Aufgaben (nur Text).
Jede Änderung setzt das Datum oben (STAND) auf heute und prüft die Datei vor dem Speichern.
Die Grafiken gehören nicht hierher, sondern zu grafik.py.
"""
import datetime, json, os, re, subprocess, sys, tempfile

DATEI = "werkzeuge/p-50420e5358/index.html"
TL = '    <div class="tl">'
TL_ENDE = "    </div></details></div>\n"
AELTER = '    <details class="aelter">'
TERMIN = '    <details class="tm"><summary><span><b>'
T_MITTE, T_ENDE = '</span></summary><div class="in">', '</div></details>\n'
T_OK = 3        # so viele erledigte Termine (✓) bleiben höchstens stehen, ältere fallen von selbst weg
MAX_AELTER, BEHALTEN = 15, 3


def raus(text):
    sys.exit("❌ " + text)


def bloecke(teil):
    """Ereignisse als (Anfang, Ende) im Text finden."""
    erg, pos = [], 0
    while (a := teil.find(TL, pos)) >= 0:
        e = teil.find(TL_ENDE, a)
        if e < 0:
            raus("Ereignis ohne Ende im Verlauf")
        pos = e + len(TL_ENDE)
        erg.append((a, pos))
    return erg


def verlauf(s):
    """Grenzen: Anfang des Verlaufs, Beginn der älteren Ereignisse, Ende des Bereichs."""
    a = s.index('<section class="tab" id="t-verlauf">')
    m = s.index(AELTER, a)
    return a, m, s.index("Noch ältere Ereignisse:", m)


def titel(b):
    return re.search(r"<summary>(.*?)</summary>", b, re.S).group(1)


def pruefen(s):
    fehler = []
    for t in ("details", "div", "ul", "section"):
        auf, zu = len(re.findall(rf"<{t}[\s>]", s)), s.count(f"</{t}>")
        if auf != zu:
            fehler.append(f"<{t}> {auf} auf, {zu} zu")
    a, m, e = verlauf(s)
    neu, alt = len(bloecke(s[a:m])), len(bloecke(s[m:e]))
    zahl = int(re.search(r'id="nAelter">(\d+)<', s).group(1))
    if neu != 3:
        fehler.append(f"{neu} statt 3 sichtbare Ereignisse")
    if alt != zahl:
        fehler.append(f"Zähler {zahl}, aber {alt} ältere Ereignisse")
    js = "\n".join(re.findall(r"<script>(.*?)</script>", s, re.S))
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
    try:
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        if r.returncode:
            fehler.append("JavaScript: " + r.stderr[:400])
    except FileNotFoundError:
        print("Hinweis: node fehlt, JavaScript nicht geprüft")
    os.unlink(f.name)
    return fehler


def eine_zeile(s, suche):
    """Genau einen Termin finden, der den Text enthält."""
    treffer = [z for z in s.splitlines(True) if z.startswith(TERMIN) and suche in z]
    if len(treffer) != 1:
        raus(f"„{suche}“ passt auf {len(treffer)} Termine (nötig: genau 1)")
    return treffer[0]


def aufgaben(s):
    a = s.index("const TODOS=[\n") + len("const TODOS=[\n")
    return a, s.index("\n];", a) + 1


def zeigen(s):
    kurz = lambda t, n=130: (t := re.sub(r"<[^>]+>", "", t).strip())[:n] + ("…" if len(t) > n else "")
    print("Stand", re.search(r'const STAND = "(.*?)"', s).group(1))
    a, m, e = verlauf(s)
    for name, teil in (("Verlauf sichtbar", s[a:m]), ("Verlauf älter", s[m:e])):
        print(f"\n{name}:")
        for x, y in bloecke(teil):
            print("  -", kurz(titel(teil[x:y])))
    print("\nTermine:")
    for z in s.splitlines():
        if z.startswith(TERMIN):
            print("  -", kurz(z.split(T_MITTE)[0]))
    print("\nDeine Aufgaben:")
    a, e = aufgaben(s)
    for k, t in re.findall(r'^  \["(.*?)","(.*?)"', s[a:e], re.M):
        print(f"  - {k}: {t}")


def main(arg):
    if not arg or arg[0] in ("-h", "--help", "hilfe"):
        print(__doc__); return
    if not os.path.exists(DATEI):
        raus("Bitte im Hauptordner von dt-profidreieck-web starten")
    s = open(DATEI, encoding="utf-8").read()
    was, w = arg[0], arg[1:]
    noetig = {"finden": 1, "ersetzen": 2, "ereignis": 2, "termin-neu": 4, "termin-ok": 2,
              "termin-weg": 1, "aufgabe-neu": 3, "aufgabe-weg": 1, "entscheidung": 2}
    if len(w) < noetig.get(was, 0):
        raus(f"„{was}“ braucht mindestens {noetig[was]} Angaben (siehe --help)")

    if was == "zeigen":
        zeigen(s); return
    if was == "finden":
        rand = int(w[1]) if len(w) > 1 else 120
        stellen = [x.start() for x in re.finditer(re.escape(w[0]), s)]
        for p in stellen[:12]:
            print(f"Zeile {s.count(chr(10), 0, p) + 1}: …{s[max(0, p - rand):p + len(w[0]) + rand]}…\n")
        print(len(stellen), "Fundstellen"); return
    if was == "pruefen":
        f = pruefen(s)
        raus("; ".join(f)) if f else print("✅ Aufbau, Zähler und JavaScript in Ordnung")
        return

    if was == "ersetzen":
        if (n := s.count(w[0])) != 1:
            raus(f"Text kommt {n}-mal vor (nötig: genau 1)")
        s = s.replace(w[0], w[1])
    elif was == "ereignis":
        punkte = "\n".join(f"        <li>{p}</li>" for p in w[1:])
        neu = (f'{TL}<span class="dot"></span><details><summary>{w[0]}</summary><div class="in">\n'
               f'      <ul class="s">\n{punkte}\n      </ul>\n{TL_ENDE}')
        a, m, e = verlauf(s)
        oben, unten = s[a:m], s[m:e]
        b = bloecke(oben)
        if len(b) != 3:
            raus(f"{len(b)} statt 3 sichtbare Ereignisse, bitte erst berichtigen")
        x, y = b[2]
        viertes = oben[x:y]
        oben = oben[:x] + oben[y:]
        oben = oben[:b[0][0]] + neu + oben[b[0][0]:]
        i = unten.index("\n") + 1
        unten = unten[:i] + viertes + unten[i:]
        alt = bloecke(unten)
        if len(alt) >= MAX_AELTER:
            for x, y in reversed(alt[BEHALTEN:]):
                unten = unten[:x] + unten[y:]
            print(f"Ältere Ereignisse von {len(alt)} auf {BEHALTEN} gekürzt")
        unten = re.sub(r'(id="nAelter">)\d+', rf"\g<1>{len(bloecke(unten))}", unten)
        s = s[:a] + oben + unten + s[e:]
    elif was == "termin-neu":
        z = eine_zeile(s, w[3])
        s = s.replace(z, f"{TERMIN}{w[0]}</b>: {w[1]}{T_MITTE}{w[2]}{T_ENDE}{z}")
    elif was == "termin-ok":
        z = eine_zeile(s, w[0])
        kopf = z.split(T_MITTE)[0]
        if "</b>: ✓" not in kopf:
            kopf = kopf.replace("</b>: ", "</b>: ✓ ", 1)
        s = s.replace(z, f"{kopf}{T_MITTE}{w[1]}{T_ENDE}")
        fertig = [x for x in s.splitlines(True) if x.startswith(TERMIN) and "</b>: ✓" in x]
        for x in fertig[:-T_OK]:
            s = s.replace(x, "")
            print("Älterer erledigter Termin entfernt:", re.sub(r"<[^>]+>", "", x.split(T_MITTE)[0]).strip())
    elif was == "termin-weg":
        s = s.replace(eine_zeile(s, w[0]), "")
    elif was in ("aufgabe-neu", "aufgabe-weg"):
        a, e = aufgaben(s)
        zeilen = s[a:e].splitlines(True)
        wo = lambda k: next((i for i, z in enumerate(zeilen) if z.startswith(f'  ["{k}",')), None)
        if was == "aufgabe-weg":
            if (i := wo(w[0])) is None:
                raus(f"Aufgabe {w[0]} nicht gefunden")
            del zeilen[i]
        else:
            if wo(w[0]) is not None:
                raus(f"Kennung {w[0]} gibt es schon")
            i = len(zeilen) if len(w) < 4 else wo(w[3])
            if i is None:
                raus(f"Aufgabe {w[3]} nicht gefunden")
            if zeilen and not zeilen[-1].rstrip().endswith(","):
                zeilen[-1] = zeilen[-1].rstrip() + ",\n"
            zeilen.insert(i, "  " + json.dumps(w[:3], ensure_ascii=False, separators=(",", ":")) + ",\n")
        s = s[:a] + "".join(zeilen) + s[e:]
    elif was == "entscheidung":
        i = s.index('<ul class="s">\n', s.index("<h2>🤝 Entscheidungen</h2>")) + len('<ul class="s">\n')
        s = s[:i] + f"      <li><b>{w[0]}</b> {w[1]}</li>\n" + s[i:]
    else:
        raus(f"„{was}“ kenne ich nicht (siehe --help)")

    s = re.sub(r'const STAND = ".*?"', f'const STAND = "{datetime.date.today():%d.%m.%Y}"', s)
    if f := pruefen(s):
        raus("Nicht gespeichert: " + "; ".join(f))
    open(DATEI, "w", encoding="utf-8").write(s)
    print("✅ gespeichert und geprüft")


main(sys.argv[1:])
