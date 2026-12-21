#!/usr/bin/env python3
"""Erzeugt die Karte „📈 Entwicklung als Grafik“ im Projekt-Dashboard (Bereich Zahlen).

Pflege bei jeder großen Auswertung: nur die Zahlen unter DATEN ändern, dann
    python3 _dashboard/grafik.py
Das Skript ersetzt im Dashboard alles zwischen <!-- GRAFIK-START … --> und <!-- GRAFIK-ENDE -->.
Achsen und Tabellen rechnet es selbst. Höchstens 8 Balken je Grafik, älteste weglassen.
Karte nie von Hand ändern. Der Ordner _dashboard wird von GitHub Pages nicht veröffentlicht.
"""
import pathlib

ZIEL = pathlib.Path(__file__).resolve().parent.parent / "werkzeuge/p-50420e5358/index.html"

# ---------------------------------------------------------------- DATEN
STAND = "21.12."

# Google-Impressionen je Woche (Montag) und Webseite – Quelle: dt-daten, daten/google.json
GOOGLE_X = ["2.11.", "9.11.", "16.11.", "23.11.", "30.11.", "7.12.", "14.12.*"]
GOOGLE = [
    ("Schweißnaht", "#d9480f", [1, 0, 1, 87, 127, 297, 238]),
    ("Hauptseite", "#1971c2", [3, 11, 10, 38, 131, 145, 145]),
    ("Schraube", "#2f9e44", [0, 0, 13, 62, 108, 97, 44]),
    ("Passung", "#9c36b5", [0, 0, 3, 28, 83, 99, 42]),
    ("Dreieck", "#e8a400", [28, 36, 20, 18, 37, 46, 16]),
]

# YouTube-Aufrufe je Woche – Quelle: vidIQ (Tageswerte)
YOUTUBE_X = ["23.11.", "30.11.", "7.12.", "14.12.*"]
YOUTUBE = [("Aufrufe", "#e03131", [0, 289, 230, 242])]

# Pinterest-Impressionen – Quelle: Windsor (pinterest_organic). Noch je Tag; sobald
# 2–3 volle Wochen da sind (Auswertung ~11.1.), auf Wochen umstellen (PINTEREST_EINHEIT = "Woche").
PINTEREST_EINHEIT = "Tag"
PINTEREST_X = ["17.12.", "18.12.", "19.12."]
PINTEREST = [
    ("Portugiesisch", "#f59f00", [23, 11, 8]),
    ("Englisch", "#4c6ef5", [19, 3, 4]),
    ("Video", "#f06595", [19, 3, 2]),
    ("Deutsch", "#12b886", [18, 2, 0]),
]
PINTEREST_TEXT = "Bis 21.12.: 1 Klick auf einen Pin, noch keiner weiter zur Webseite. Pinterest meldet die letzten 1–2 Tage verspätet."

# LinkedIn je Beitrag – Quelle: Dieters Screenshots („Statistik anzeigen“). None = noch nicht erschienen.
LINKEDIN_STAND = "20.12."
LINKEDIN = [  # Nr., Thema, Datum, Impressionen, erreichte Personen, Reaktionen, Kommentare
    ("L01", "Schweißnaht", "15.12.", 103, 38, 0, 1),
    ("L02", "Passung", "17.12.", 35, 19, 1, 1),
    ("L03", "Schraube", "7.1.", None, None, None, None),
    ("L04", "Knotenblech", "12.1.", None, None, None, None),
    ("L05", "Dreieck", "14.1.", None, None, None, None),
]

FUSSNOTE = "* Woche noch unvollständig (Google bis 19.12., YouTube bis 18.12.)."
# ----------------------------------------------------------------------

B, L, UNTEN, OBEN = 340, 30, 26, 16
FARBE_IMPR, FARBE_PERS = "#1c7ed6", "#74c0fc"


def achse(maxwert):
    """Runde Schrittweite, 3–5 Linien, oben Platz für die Zahl."""
    for schritt in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000, 10000):
        if maxwert / schritt <= 4.2:
            break
    return schritt, max(maxwert, schritt)


def rahmen(hoehe, name, maxwert):
    schritt, mx = achse(maxwert)
    boden, raum = hoehe - UNTEN, hoehe - UNTEN - OBEN
    y = lambda v: boden - v / mx * raum
    o = [f'<svg viewBox="0 0 {B} {hoehe}" role="img" aria-label="{name}">']
    v = 0
    while v <= mx:
        o.append(f'<line x1="{L}" x2="{B}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="currentColor" stroke-opacity=".25" stroke-width=".6"/>'
                 f'<text x="{L-4}" y="{y(v)+3:.1f}" font-size="9" text-anchor="end" fill="currentColor" opacity=".6">{v}</text>')
        v += schritt
    return o, y, boden


def zahl(x, y, t):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="9" text-anchor="middle" fill="currentColor">{t}</text>'


def unter(x, y, t):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="8.5" text-anchor="middle" fill="currentColor" opacity=".75">{t}</text>'


def gestapelt(xs, reihen, name, hoehe):
    for n, _, w in reihen:
        assert len(w) == len(xs), f"{name}: {n} hat {len(w)} Werte statt {len(xs)}"
    summen = [sum(r[2][i] for r in reihen) for i in range(len(xs))]
    o, y, boden = rahmen(hoehe, name, max(summen))
    feld = (B - L - 6) / len(xs)
    breit = min(feld - 8, 56)
    for i, x in enumerate(xs):
        mitte, unten = L + feld * (i + .5), 0
        for n, farbe, w in reihen:
            if w[i]:
                o.append(f'<rect x="{mitte-breit/2:.1f}" y="{y(unten+w[i]):.1f}" width="{breit:.1f}" height="{y(unten)-y(unten+w[i]):.1f}" fill="{farbe}"/>')
                unten += w[i]
        o += [zahl(mitte, y(unten) - 3, summen[i]), unter(mitte, boden + 12, x)]
    return "".join(o) + "</svg>"


def linkedin():
    hoehe = 160
    o, y, boden = rahmen(hoehe, "LinkedIn je Beitrag", max(b[3] or 0 for b in LINKEDIN))
    feld = (B - L - 6) / len(LINKEDIN)
    for i, (nr, thema, datum, impr, pers, _, _) in enumerate(LINKEDIN):
        m = L + feld * (i + .5)
        if impr is None:
            o.append(f'<rect x="{m-20:.1f}" y="{boden-26}" width="40" height="26" fill="none" stroke="currentColor" stroke-opacity=".45" stroke-dasharray="3 2"/>'
                     + unter(m, boden - 10, "geplant"))
        else:
            for dx, w, f in ((-20, impr, FARBE_IMPR), (1, pers, FARBE_PERS)):
                o.append(f'<rect x="{m+dx:.1f}" y="{y(w):.1f}" width="19" height="{boden-y(w):.1f}" fill="{f}"/>' + zahl(m + dx + 9.5, y(w) - 3, w))
        o += [unter(m, boden + 11, f"{nr} · {datum}"), unter(m, boden + 21, thema)]
    return "".join(o) + "</svg>"


def legende(paare):
    return '<div class="gleg">' + "".join(f'<span><i style="background:{f}"></i>{n}</span>' for n, f in paare) + "</div>"


def tabelle(titel, kopf, zeilen):
    th = "".join(f'<th{" class=n" if i else ""}>{k}</th>' for i, k in enumerate(kopf))
    tr = "\n".join("<tr>" + "".join(f'<td{" class=n" if i else ""}>{z}</td>' for i, z in enumerate(r)) + "</tr>" for r in zeilen)
    return f'<details><summary class="s">{titel}</summary><div class="scroll"><table><tr>{th}</tr>\n{tr}</table></div></details>'


def reihen_tabelle(titel, erste, xs, reihen):
    return tabelle(titel, [erste] + [r[0] for r in reihen] + ["Summe"],
                   [[x] + [r[2][i] for r in reihen] + [sum(r[2][i] for r in reihen)] for i, x in enumerate(xs)])


def karte():
    ueber = lambda t: f'<p class="s" style="margin-top:14px"><b>{t}</b></p>'
    li_zeilen = [[f"{nr} {thema}", datum] + ["geplant" if v is None else v for v in w[:1]] + ["–" if v is None else v for v in w[1:]]
                 for nr, thema, datum, *w in LINKEDIN]
    return "\n    ".join([
        '<div class="card gk">',
        "<style>.gleg{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:11px}.gleg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}.gk svg{width:100%;height:auto;display:block}</style>",
        "<h2>📈 Entwicklung als Grafik</h2>",
        f'<p class="s muted">Stand {STAND} · die Zahl über dem Balken ist die Summe · Einzelwerte zum Aufklappen</p>',
        ueber("Google – wie oft deine Seiten gezeigt wurden (pro Woche)"),
        gestapelt(GOOGLE_X, GOOGLE, "Google-Impressionen pro Woche", 190),
        legende([(n, f) for n, f, _ in GOOGLE]),
        reihen_tabelle("Zahlen je Webseite und Woche", "Woche ab", GOOGLE_X, GOOGLE),
        ueber("YouTube – Aufrufe aller Videos und Shorts (pro Woche)"),
        gestapelt(YOUTUBE_X, YOUTUBE, "YouTube-Aufrufe pro Woche", 150),
        ueber(f"Pinterest – wie oft deine Pins gezeigt wurden (pro {PINTEREST_EINHEIT})"),
        gestapelt(PINTEREST_X, PINTEREST, f"Pinterest-Impressionen pro {PINTEREST_EINHEIT}", 150),
        legende([(n, f) for n, f, _ in PINTEREST]),
        f'<p class="s muted">{PINTEREST_TEXT}</p>',
        reihen_tabelle(f"Zahlen je Sprache und {PINTEREST_EINHEIT}", PINTEREST_EINHEIT if PINTEREST_EINHEIT == "Tag" else "Woche ab", PINTEREST_X, PINTEREST),
        ueber("LinkedIn – deine Beiträge"),
        linkedin(),
        legende([("Impressionen (wie oft gezeigt)", FARBE_IMPR), ("erreichte Personen", FARBE_PERS)]),
        f'<p class="s muted">Stand {LINKEDIN_STAND}, aus deinen Screenshots.</p>',
        tabelle("Zahlen je Beitrag", ["Beitrag", "Datum", "Impr.", "Pers.", "Reakt.", "Komm."], li_zeilen),
        f'<p class="s muted">{FUSSNOTE}</p>',
    ]) + "\n  </div>"


if __name__ == "__main__":
    s = ZIEL.read_text(encoding="utf-8")
    start, ende = "  <!-- GRAFIK-START", "<!-- GRAFIK-ENDE -->"
    assert s.count(start) == 1 and s.count(ende) == 1, "Markierungen fehlen im Dashboard"
    a = s.index("-->\n", s.index(start)) + 4
    b = s.index("  " + ende)
    ZIEL.write_text(s[:a] + "  " + karte() + "\n" + s[b:], encoding="utf-8")
    print("Grafik-Karte neu geschrieben, Stand", STAND)
