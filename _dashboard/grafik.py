#!/usr/bin/env python3
"""Erzeugt im Projekt-Dashboard (Bereich Zahlen) die Karte „📈 Entwicklung als Grafik“ und
die Grafiken in der Karte „▶️ YouTube“, dazu im Bereich Pins die Karte „📊 Pinterest-Auswertung“.

Pflege bei jeder großen Auswertung:
  1. werkzeuge/m-1cd737239a/youtube.json neu schreiben (vidIQ) – daraus kommen alle YouTube-Grafiken
  2. Pinterest: dt-daten neben diesem Repo klonen (git pull), die Zahlen liest das Skript dann selbst und
     merkt sie sich in _dashboard/pinterest.json; nur die Beurteilung (PIN_URTEIL …) von Hand anpassen
     die übrigen Zahlen unter DATEN ändern
  3. python3 _dashboard/grafik.py
Das Skript ersetzt im Dashboard alles zwischen <!-- GRAFIK-START … --> und <!-- GRAFIK-ENDE -->
sowie zwischen <!-- YTGRAFIK-START … --> und <!-- YTGRAFIK-ENDE --> (YouTube) und PINGRAFIK (Pins).
Achsen und Tabellen rechnet es selbst. Höchstens 8 Balken je Grafik, älteste weglassen.
Karte nie von Hand ändern. Der Ordner _dashboard wird von GitHub Pages nicht veröffentlicht.
"""
import datetime
import json
import pathlib

ZIEL = pathlib.Path(__file__).resolve().parent.parent / "werkzeuge/p-50420e5358/index.html"
YT = json.loads((ZIEL.parent.parent / "m-1cd737239a/youtube.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- DATEN
STAND = "29.12."

# Wochen laufen von Montag bis Sonntag. Unter jedem Balken steht der erste und der letzte Tag mit Zahlen;
# ein * kommt von selbst dazu, wenn der Woche am Ende noch Tage fehlen.
# Google-Impressionen je Woche und Webseite – Quelle: dt-daten, daten/google.json
GOOGLE_AB, GOOGLE_BIS = "2026-11-02", "2026-12-27"  # Montag des ersten Balkens, letzter Tag mit Zahlen
GOOGLE = [
    ("Schweißnaht", "#d9480f", [1, 0, 1, 87, 127, 297, 242, 293]),
    ("Hauptseite", "#1971c2", [3, 11, 10, 38, 131, 145, 167, 196]),
    ("Schraube", "#2f9e44", [0, 0, 13, 62, 108, 97, 47, 46]),
    ("Passung", "#9c36b5", [0, 0, 3, 28, 83, 99, 53, 66]),
    ("Dreieck", "#e8a400", [28, 36, 20, 18, 37, 46, 17, 8]),
]

# Pinterest: Zahlen kommen aus dt-daten/daten/pinterest.json (jeden Montag neu). Von Hand nur die Beurteilung.
PIN_URTEIL_AM = "1.1."
PIN_KURZ = ("Die Pins werden noch sehr wenig gezeigt, und von dort kam bisher niemand auf deine Webseite. "
            "Nach gut zwei Wochen ist das aber noch kein Urteil. Im Moment nichts ändern und bis zur Auswertung um den 11.1. beobachten.")
PIN_URTEIL = [
    ("🔴", "Reichweite", "Nach dem ersten Tag (79) waren es meist 5 bis 20 Anzeigen am Tag, über die Feiertage eher weniger."),
    ("🔴", "Besuche auf der Webseite", "Noch keiner. Ein Pin wurde bisher angeklickt: Dreieck Deutsch am 17.12."),
    ("🟡", "Sprachen", "Portugiesisch liegt vorn, das sagt aber noch wenig (siehe „Was fällt auf?“)."),
    ("🟡", "Programme", "Schweißnaht wird am häufigsten gezeigt (71), dann Dreieck (52), Passung (46) und Schraube (40)."),
]
PIN_AUFFAELLIG = [
    "<b>Drei portugiesische Pins sind immer gleich:</b> Schraube, Passung und Schweißnaht haben an jedem Tag genau dieselbe Zahl. "
    "Vermutlich wurden sie zusammen auf deiner Pinnwand angesehen, wo die neuesten oben stehen. Das zeigt also noch kein Interesse aus Brasilien.",
    "<b>Schweißnaht Englisch</b> ist der stärkste Pin außerhalb dieser Gruppe. Er wurde an 11 von 15 Tagen gezeigt, also recht gleichmäßig.",
    "<b>Der 17.12. ist ein Ausreißer:</b> Am ersten Tag mit Zahlen wurden alle 16 Pins gezeigt, vermutlich auch durch unsere eigenen Kontrollen. Ganze Wochen ab dem 21.12. lassen sich besser vergleichen.",
]
PIN_VORSCHLAG = "Jetzt keine neuen Pins. Um den 11.1. entscheiden wir mit mehr Zahlen, ob sich weitere lohnen. Wichtiger als Anzeigen sind Klicks zur Webseite und gemerkte Pins."

# LinkedIn je Beitrag – Quelle: Dieters Screenshots („Statistik anzeigen“). None = noch nicht erschienen.
LINKEDIN_STAND = "29.12."
LINKEDIN_ONLINE = {"L03"}  # erschienen, aber noch ohne Zahlen aus Screenshots
LINKEDIN = [  # Nr., Thema, Datum, Impressionen, erreichte Personen, Reaktionen, Kommentare
    ("L01", "Schweißnaht", "15.12.", 113, 38, 0, 1),
    ("L02", "Passung", "17.12.", 48, 20, 1, 1),
    ("L03", "Schraube", "1.1.", None, None, None, None),
    ("L04", "Knotenblech", "7.1.", None, None, None, None),
    ("L05", "Dreieck", "12.1.", None, None, None, None),
]
# ----------------------------------------------------------------------

PIN_DATEI = pathlib.Path(__file__).resolve().parent / "pinterest.json"
PIN_QUELLE = pathlib.Path(__file__).resolve().parent.parent.parent / "dt-daten/daten/pinterest.json"
PIN_SPRACHEN = [("pt", "Portugiesisch", "#f59f00"), ("en", "Englisch", "#4c6ef5"), ("video", "Video", "#f06595"), ("de", "Deutsch", "#12b886")]


def pinterest_daten():
    """Liegt dt-daten nebenan, die Tageswerte von dort zusammenfassen und in pinterest.json merken; sonst die gemerkten nehmen."""
    if PIN_QUELLE.exists():
        q = json.loads(PIN_QUELLE.read_text(encoding="utf-8"))
        tage, pins = {}, []
        for p in q["pins"]:
            for tag, *w in p["tage"]:
                z = tage.setdefault(tag, [0] * 7)  # PT, EN, Video, DE, gemerkt, Klick auf Pin, Klick zur Webseite
                z[[k for k, *_ in PIN_SPRACHEN].index(p["sprache"])] += w[0]
                for i in (1, 2, 3):
                    z[3 + i] += w[i]
            pins.append([p["programm"], p["sprache"]] + [sum(x[i] for x in p["tage"]) for i in (1, 2, 3, 4)])
        neu = {"_hinweis": "Erzeugt von grafik.py aus dt-daten/daten/pinterest.json – nicht von Hand ändern. tage = [Tag, PT, EN, Video, DE, gemerkt, Klicks auf Pin, Klicks zur Webseite], pins = [Programm, Sprache, Anzeigen, gemerkt, Klicks auf Pin, Klicks zur Webseite]",
               "stand": q["stand"][:10], "bis": q["bis"], "follower": q["konto"][-1]["follower"] if q.get("konto") else None,
               "tage": [[t] + tage[t] for t in sorted(tage)], "pins": pins}
        if not PIN_DATEI.exists() or neu["stand"] >= json.loads(PIN_DATEI.read_text(encoding="utf-8"))["stand"]:
            zeilen = lambda liste: "[\n  " + ",\n  ".join(json.dumps(x, ensure_ascii=False) for x in liste) + "\n ]"
            PIN_DATEI.write_text("{\n " + ",\n ".join(f'"{k}": ' + (zeilen(v) if isinstance(v, list) else json.dumps(v, ensure_ascii=False)) for k, v in neu.items()) + "\n}\n", encoding="utf-8")
    return json.loads(PIN_DATEI.read_text(encoding="utf-8"))


PIN = pinterest_daten()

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


def kurz(tag):
    d = datetime.date.fromisoformat(tag)
    return f"{d.day}.{d.month}."


def wochennamen(ab, bis, letzte=8):
    """Beschriftung „21.12.|–27.12.“ für jede Woche zwischen erstem und letztem Tag mit Zahlen (| = Zeilenwechsel)."""
    erster, ende = datetime.date.fromisoformat(ab), datetime.date.fromisoformat(bis)
    mo, xs = erster - datetime.timedelta(days=erster.weekday()), []
    while mo <= ende:
        so = mo + datetime.timedelta(days=6)
        xs.append(f"{kurz(max(mo, erster).isoformat())}|–{kurz(min(so, ende).isoformat())}" + ("*" if so > ende else ""))
        mo += datetime.timedelta(days=7)
    return xs[-letzte:]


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
        o.append(zahl(mitte, y(unten) - 3, summen[i]))
        o += [unter(mitte, boden + 11 + 10 * z, t) for z, t in enumerate(x.split("|"))]
    return "".join(o) + "</svg>"


def linkedin():
    hoehe = 160
    o, y, boden = rahmen(hoehe, "LinkedIn je Beitrag", max(b[3] or 0 for b in LINKEDIN))
    feld = (B - L - 6) / len(LINKEDIN)
    for i, (nr, thema, datum, impr, pers, _, _) in enumerate(LINKEDIN):
        m = L + feld * (i + .5)
        if impr is None:
            o.append(f'<rect x="{m-20:.1f}" y="{boden-26}" width="40" height="26" fill="none" stroke="currentColor" stroke-opacity=".45" stroke-dasharray="3 2"/>'
                     + unter(m, boden - 10, "online" if nr in LINKEDIN_ONLINE else "geplant"))
        else:
            for dx, w, f in ((-20, impr, FARBE_IMPR), (1, pers, FARBE_PERS)):
                o.append(f'<rect x="{m+dx:.1f}" y="{y(w):.1f}" width="19" height="{boden-y(w):.1f}" fill="{f}"/>' + zahl(m + dx + 9.5, y(w) - 3, w))
        o += [unter(m, boden + 11, f"{nr} · {datum}"), unter(m, boden + 21, thema)]
    return "".join(o) + "</svg>"


def wochen(zeilen):
    """Tageswerte [Tag, a, b, …] zu Wochen ab Montag zusammenzählen; höchstens die letzten 8."""
    w = {}
    for tag, *werte in zeilen:
        d = datetime.date.fromisoformat(tag)
        mo = d - datetime.timedelta(days=d.weekday())
        w[mo] = [x + y for x, y in zip(w.get(mo, [0] * len(werte)), werte)]
    return wochennamen(zeilen[0][0], zeilen[-1][0]), [list(r) for r in zip(*[w[m] for m in sorted(w)][-8:])]


F_VIDEO, F_SHORT = "#e03131", "#ff922b"
F_HERKUNFT = ["#20c997", "#ff922b", "#e03131", "#4dabf7", "#9775fa", "#868e96"]
F_KURVE = {"Y01": ("Dreieck", "#e8a400"), "Y02": ("Knotenblech", "#339af0"), "Y03": ("Schraube", "#2f9e44"),
           "Y04": ("Passung", "#be4bdb"), "Y05": ("Schweißnaht", "#f4511e"), "G01": ("Startvideo", "#e64980")}


def youtube_wochen():
    xs, (videos, shorts) = wochen(YT["tageArt"])
    return xs, [("Videos", F_VIDEO, videos), ("Shorts", F_SHORT, shorts)]


def rangliste():
    """Waagerechte Balken: Aufrufe je Video, meistgesehenes oben."""
    v = sorted(YT["videos"], key=lambda x: -x["aufrufe"])
    mx, zeile, links = v[0]["aufrufe"], 19, 118
    o = [f'<svg viewBox="0 0 {B} {len(v)*zeile+4}" role="img" aria-label="Aufrufe je Video">']
    for i, x in enumerate(v):
        y, short = i * zeile + 2, x["nr"].startswith("S")
        name = x.get("kurz") or x["titel"]
        breite = x["aufrufe"] / mx * (B - links - 30)
        o.append(f'<text x="{links-6}" y="{y+11}" font-size="9" text-anchor="end" fill="currentColor">{name}</text>'
                 f'<rect x="{links}" y="{y+2}" width="{breite:.1f}" height="12" rx="3" fill="{F_SHORT if short else F_VIDEO}"/>'
                 f'<text x="{links+breite+4:.1f}" y="{y+11}" font-size="9" fill="currentColor">{x["aufrufe"]}</text>')
    return "".join(o) + "</svg>"


def zuschauerkurve():
    hoehe = 170
    o, y, boden = rahmen(hoehe, "Wie lange die Zuschauer dranbleiben", 100)
    px = lambda p: L + 4 + p / 100 * (B - L - 12)
    for v in YT["videos"]:
        if "kurve" in v:
            pkt = " ".join(f"{px(p):.1f},{y(min(w, 100)):.1f}" for p, w in v["kurve"])
            o.append(f'<polyline points="{pkt}" fill="none" stroke="{F_KURVE[v["nr"]][1]}" stroke-width="2" stroke-linejoin="round"/>')
    for p, t in ((0, "Anfang"), (25, "¼"), (50, "Mitte"), (75, "¾"), (100, "Ende")):
        o.append(unter(max(L + 14, min(px(p), B - 12)), boden + 12, t))
    return "".join(o) + "</svg>"


def yt_karte():
    ueber = lambda t: f'<p class="s" style="margin-top:14px"><b>{t}</b></p>'
    xs, hk = wochen(YT["tageHerkunft"])
    herkunft = [(n, f, w) for n, f, w in zip(YT["tageHerkunftSpalten"], F_HERKUNFT, hk)]
    _, (_, sh) = wochen(YT["tageArt"])
    alle, shorts = sum(a + b for _, a, b in YT["tageArt"]), sum(b for *_, b in YT["tageArt"])
    kurven = [v for v in YT["videos"] if "kurve" in v]
    kpi = lambda k, w, u: f'<div class="kpi"><small>{k}</small><b>{w}</b><small>{u}</small></div>'
    beste = max(YT["videos"], key=lambda v: v["aufrufe"])
    return "\n    ".join([
        '<div class="gk">',
        f'<p class="s muted">Stand {STAND} · Aufrufe bis {kurz(YT["tageArt"][-1][0])} (YouTube meldet 1–2 Tage später)</p>',
        '<div class="grid">' + kpi("Aufrufe", alle, "seit 30.11.") + kpi("Abonnenten", YT["kanal"]["abos"], f'{YT["kanal"]["videos"]} Videos und Shorts')
        + kpi("Aufrufe der Shorts", f"{shorts}", f"{round(shorts/alle*100)} % aller Aufrufe") + kpi("YouTube-Suche", sum(hk[2]), f"letzte Woche {hk[2][-1]}, davor {hk[2][-2]}") + "</div>",
        ueber("Woher kommen die Zuschauer? (Aufrufe pro Woche)"),
        gestapelt(xs, herkunft, "Herkunft der YouTube-Aufrufe pro Woche", 190),
        legende([(n, f) for n, f, _ in herkunft]),
        reihen_tabelle("Zahlen je Herkunft und Woche", "Woche", xs, herkunft),
        ueber("Welche Videos laufen am besten? (Aufrufe insgesamt)"),
        rangliste(),
        legende([("Video", F_VIDEO), ("Short", F_SHORT)]),
        ueber("Wie lange bleiben die Zuschauer dran? (in % der Zuschauer)"),
        zuschauerkurve(),
        legende([F_KURVE[v["nr"]] for v in kurven]),
        '<div class="erkl"><b>So liest du das:</b> Die Linie beginnt bei 100 %. Fällt sie steil, springen dort viele ab. Bei allen fünf Videos ist nach '
        f'{min(v["halbeNach"] for v in kurven)}–{max(v["halbeNach"] for v in kurven)} Sekunden die Hälfte weg. Von denen, die dann noch da sind, bleibt meist mehr als die Hälfte bis zum Ende. '
        'Die ersten Sekunden sind also am wichtigsten. (Noch wenige Zuschauer, deshalb nur ein erster Hinweis.'
        + (f' Kurven: Stand {kurz(YT["kurveStand"])}' if YT.get("kurveStand") else '') + ')</div>',
        tabelle("Zahlen je Video", ["Video", "Aufrufe", "aktiv", "Ø Sek.", "Ø gesehen", "Likes"],
                [[f'{v["nr"]} {v.get("kurz") or v["titel"]}', v["aufrufe"], v["aktiv"], v["dauer"], f'{round(v["prozent"])} %', v["likes"]]
                 for v in sorted(YT["videos"], key=lambda x: -x["aufrufe"])]),
        '<p class="s muted">„Aktiv“ = Zuschauer, die wirklich hinschauen. YouTube zählt einen Aufruf schon ab dem ersten Bild. '
        "Länder: " + ", ".join(f"{n} {w}" for n, w in YT["laender"]) + " – die übrigen nennt YouTube bei so kleinen Zahlen noch nicht.</p>",
        '<p class="s muted">* Woche noch unvollständig.</p>',
    ]) + "\n    </div>"


def pin_wochen(nur_ganze):
    """Anzeigen je Sprache und Woche; nur_ganze lässt die laufende Woche weg."""
    bis = datetime.date.fromisoformat(PIN["tage"][-1][0])
    if nur_ganze:
        bis -= datetime.timedelta(days=(bis.weekday() + 1) % 7)
    xs, w = wochen([z[:5] for z in PIN["tage"] if z[0] <= bis.isoformat()])
    return xs, [(n, f, x) for (_, n, f), x in zip(PIN_SPRACHEN, w)]


def pin_summe(i):
    return sum(z[i] for z in PIN["tage"])


def pin_rangliste():
    """Waagerechte Balken: Anzeigen je Pin in der Farbe der Sprache, meistgezeigte oben."""
    name = {k: (n, f) for k, n, f in PIN_SPRACHEN}
    v = sorted(PIN["pins"], key=lambda x: -x[2])
    mx, zeile, links = max(v[0][2], 1), 19, 138
    o = [f'<svg viewBox="0 0 {B} {len(v)*zeile+4}" role="img" aria-label="Anzeigen je Pin">']
    for i, (prog, sp, anz, *_) in enumerate(v):
        y, breite = i * zeile + 2, anz / mx * (B - links - 30)
        o.append(f'<text x="{links-6}" y="{y+11}" font-size="9" text-anchor="end" fill="currentColor">{prog} {name[sp][0]}</text>'
                 f'<rect x="{links}" y="{y+2}" width="{breite:.1f}" height="12" rx="3" fill="{name[sp][1]}"/>'
                 f'<text x="{links+breite+4:.1f}" y="{y+11}" font-size="9" fill="currentColor">{anz}</text>')
    return "".join(o) + "</svg>"


def pin_karte():
    ueber = lambda t: f'<p class="s" style="margin-top:14px"><b>{t}</b></p>'
    kpi = lambda k, w, u: f'<div class="kpi"><small>{k}</small><b>{w}</b><small>{u}</small></div>'
    alle, gemerkt, klick, seite = sum(pin_summe(i) for i in range(1, 5)), pin_summe(5), pin_summe(6), pin_summe(7)
    ab, bis = kurz(PIN["tage"][0][0]), kurz(PIN["bis"])
    xs, reihen = pin_wochen(False)
    farben = legende([(n, f) for _, n, f in PIN_SPRACHEN])
    sprache = {k: n for k, n, _ in PIN_SPRACHEN}
    return "\n    ".join([
        f'<details class="card klapp" id="pinauswertung"><summary><h2>📊 Pinterest-Auswertung</h2><span class="kurz">{alle} Anzeigen · {seite} Klicks zur Webseite · Daten bis {bis}</span></summary><div class="in"><div class="gk">',
        f'<p class="s muted">Stand {kurz(PIN["stand"])} · gezählt ab {ab} (Unternehmenskonto) bis {bis} · die letzten 2 bis 3 Tage wachsen noch. „Anzeigen“ = wie oft ein Pin jemandem gezeigt wurde.</p>',
        f"<p><b>Kurz gesagt:</b> {PIN_KURZ}</p>",
        '<div class="grid">' + kpi("Anzeigen", alle, f"seit {ab}") + kpi("Klicks auf Pins", klick, "Pin groß geöffnet")
        + kpi("Klicks zur Webseite", seite, "das Ziel") + kpi("Gemerkt", gemerkt, f'{PIN["follower"]} Follower') + "</div>",
        ueber("Wie oft wurden deine Pins gezeigt? (pro Woche)"),
        gestapelt(xs, reihen, "Pinterest-Anzeigen pro Woche", 160),
        farben,
        reihen_tabelle("Zahlen je Sprache und Woche", "Woche", xs, reihen),
        ueber(f"Welche Pins werden am häufigsten gezeigt? (seit {ab})"),
        pin_rangliste(),
        farben,
        tabelle("Zahlen je Pin", ["Pin", "Anzeigen", "Klicks", "zur Seite", "gemerkt"],
                [[f"{p} {sprache[sp]}", a, k, w, g] for p, sp, a, g, k, w in sorted(PIN["pins"], key=lambda x: -x[2])]),
        f'<p style="margin-top:14px"><b>Beurteilung vom {PIN_URTEIL_AM}</b> <span class="muted s">🟢 läuft gut · 🟡 beobachten · 🔴 schwach</span></p>',
        '<div class="scroll"><table><tr><th>Bereich</th><th>Urteil</th></tr>'
        + "".join(f"<tr><td>{a} <b>{b}</b></td><td>{t}</td></tr>" for a, b, t in PIN_URTEIL) + "</table></div>",
        '<details><summary>Was fällt auf?</summary><div class="in">' + "".join(f"<p>{t}</p>" for t in PIN_AUFFAELLIG) + "</div></details>",
        f"<p><b>Vorschlag:</b> {PIN_VORSCHLAG}</p>",
        '<p class="s muted">* Woche noch unvollständig.</p>' if xs[-1].endswith("*") else "",
    ]) + "\n  </div></div></details>"


def legende(paare):
    return '<div class="gleg">' + "".join(f'<span><i style="background:{f}"></i>{n}</span>' for n, f in paare) + "</div>"


def tabelle(titel, kopf, zeilen):
    th = "".join(f'<th{" class=n" if i else ""}>{k}</th>' for i, k in enumerate(kopf))
    tr = "\n".join("<tr>" + "".join(f'<td{" class=n" if i else ""}>{z}</td>' for i, z in enumerate(r)) + "</tr>" for r in zeilen)
    return f'<details><summary class="s">{titel}</summary><div class="scroll"><table><tr>{th}</tr>\n{tr}</table></div></details>'


def reihen_tabelle(titel, erste, xs, reihen):
    return tabelle(titel, [erste] + [r[0] for r in reihen] + ["Summe"],
                   [[x.replace("|", "")] + [r[2][i] for r in reihen] + [sum(r[2][i] for r in reihen)] for i, x in enumerate(xs)])


def karte():
    ueber = lambda t: f'<p class="s" style="margin-top:14px"><b>{t}</b></p>'
    li_zeilen = [[f"{nr} {thema}", datum] + [("online" if nr in LINKEDIN_ONLINE else "geplant") if v is None else v for v in w[:1]] + ["–" if v is None else v for v in w[1:]]
                 for nr, thema, datum, *w in LINKEDIN]
    google_x, (pinterest_x, pinterest) = wochennamen(GOOGLE_AB, GOOGLE_BIS), pin_wochen(True)
    pin_klick, pin_seite = pin_summe(6), pin_summe(7)
    return "\n    ".join([
        '<div class="card gk">',
        "<style>.gleg{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:11px}.gleg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}.gk svg{width:100%;height:auto;display:block}</style>",
        "<h2>📈 Entwicklung als Grafik</h2>",
        f'<p class="s muted">Stand {STAND} · Jeder Balken ist eine Woche (Montag bis Sonntag), darunter stehen erster und letzter Tag. Die Zahl oben ist die Summe. Die laufende Woche kommt dazu, wenn sie vorbei ist.</p>',
        ueber("Google – wie oft deine Seiten gezeigt wurden (pro Woche)"),
        gestapelt(google_x, GOOGLE, "Google-Impressionen pro Woche", 190),
        legende([(n, f) for n, f, _ in GOOGLE]),
        reihen_tabelle("Zahlen je Webseite und Woche", "Woche", google_x, GOOGLE),
        ueber("YouTube – Aufrufe aller Videos und Shorts (pro Woche)"),
        gestapelt(*youtube_wochen(), "YouTube-Aufrufe pro Woche", 150),
        legende([("Videos", F_VIDEO), ("Shorts", F_SHORT)]),
        '<p class="s muted">Mehr dazu weiter unten in der Karte „▶️ YouTube“: Herkunft, Rangliste und wie lange die Zuschauer dranbleiben.</p>',
        ueber("Pinterest – wie oft deine Pins gezeigt wurden (pro Woche)"),
        gestapelt(pinterest_x, pinterest, "Pinterest-Impressionen pro Woche", 150),
        legende([(n, f) for n, f, _ in pinterest]),
        f'<p class="s muted">Gezählt wird erst ab 17.12. (Unternehmenskonto), die erste Woche hat also nur 4 Tage. Bis {kurz(PIN["bis"])}: {pin_klick} {"Klick auf einen Pin" if pin_klick == 1 else "Klicks auf Pins"}, {pin_seite or "noch keiner"} weiter zur Webseite. Mehr dazu im Bereich „📌 Pins“, ganz unten.</p>',
        reihen_tabelle("Zahlen je Sprache und Woche", "Woche", pinterest_x, pinterest),
        ueber("LinkedIn – deine Beiträge"),
        linkedin(),
        legende([("Impressionen (wie oft gezeigt)", FARBE_IMPR), ("erreichte Personen", FARBE_PERS)]),
        f'<p class="s muted">Stand {LINKEDIN_STAND}, aus deinen Screenshots.</p>',
        tabelle("Zahlen je Beitrag", ["Beitrag", "Datum", "Impr.", "Pers.", "Reakt.", "Komm."], li_zeilen),
        f'<p class="s muted">* Woche noch unvollständig (Google bis {kurz(GOOGLE_BIS)}, YouTube bis {kurz(YT["tageArt"][-1][0])}).</p>',
    ]) + "\n  </div>"


def ersetze(s, marke, inhalt, einzug):
    start, ende = f"<!-- {marke}-START", f"<!-- {marke}-ENDE -->"
    assert s.count(start) == 1 and s.count(ende) == 1, f"Markierung {marke} fehlt im Dashboard"
    a = s.index("-->\n", s.index(start)) + 4
    b = s.index(ende)
    return s[:a] + einzug + inhalt + "\n" + einzug + s[b:]


if __name__ == "__main__":
    s = ZIEL.read_text(encoding="utf-8")
    s = ersetze(s, "GRAFIK", karte(), "  ")
    s = ersetze(s, "YTGRAFIK", yt_karte(), "    ")
    s = ersetze(s, "PINGRAFIK", pin_karte(), "  ")
    ZIEL.write_text(s, encoding="utf-8")
    print("Grafiken neu geschrieben, Stand", STAND, "· Pinterest bis", PIN["bis"])
