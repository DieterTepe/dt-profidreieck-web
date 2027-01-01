#!/usr/bin/env python3
"""Dashboard und Monitor im eigenen Browser ansehen, bevor etwas veröffentlicht wird.

Aufruf im Hauptordner des Repos:
  python3 _dashboard/ansehen.py dashboard zahlen                     ganzer Bereich
  python3 _dashboard/ansehen.py dashboard pins "Pinterest-Auswertung"  nur die Karte mit dieser Überschrift (wird aufgeklappt)
  python3 _dashboard/ansehen.py monitor yt                           Bereich des Monitors, mit den Zahlen aus ../dt-daten

Bereiche Dashboard: start, seiten, verlauf, zahlen, pins, werkzeuge
Bereiche Monitor:   start, search, gh, yt, lh, set (die gültigen Namen nennt das Skript, wenn einer nicht stimmt)

Geprüft werden Handy hell, Handy dunkel und Tablet: JavaScript-Fehler und ob die Seite breiter ist als der Bildschirm.
Die Bilder liegen danach in /tmp/ansehen/ und werden mit dem Werkzeug Read angesehen. Es wird nichts verändert.
Hinweise auf accounts.google.com (403) im Protokoll sind harmlos: Das fragt Chrome selbst, nicht unsere Seite.
Der Monitor bekommt statt GitHub die Dateien aus ../dt-daten/daten (kein Token nötig).
"""
import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright

ORDNER = {"dashboard": "werkzeuge/p-50420e5358/", "monitor": "werkzeuge/m-1cd737239a/"}
DATEN = "../dt-daten/daten/"
ZIEL = "/tmp/ansehen"
GROESSEN = (("handy-hell", 412, "light"), ("handy-dunkel", 412, "dark"), ("tablet", 900, "light"))
CHROME = "/usr/bin/google-chrome"


class Still(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def github(route):
    """Beantwortet die GitHub-Abfragen des Monitors aus dem Nachbarordner dt-daten."""
    u = route.request.url
    m = re.search(r"/contents/daten/(\w+)\.json", u)
    if m and os.path.exists(DATEN + m[1] + ".json"):
        return route.fulfill(status=200, content_type="application/json",
                             body=open(DATEN + m[1] + ".json", encoding="utf-8").read())
    if u.endswith("/repos/DieterTepe/dt-daten"):
        return route.fulfill(status=200, json={"name": "dt-daten"})
    return route.fulfill(status=404, json={"message": "nicht da"})


def main(arg):
    if len(arg) < 2 or arg[0] not in ORDNER:
        sys.exit(__doc__)
    was, bereich, karte = arg[0], arg[1], (arg[2] if len(arg) > 2 else None)
    if not os.path.exists(ORDNER[was]):
        sys.exit("Bitte im Hauptordner von dt-profidreieck-web starten.")
    if was == "monitor" and not os.path.exists(DATEN):
        sys.exit("dt-daten fehlt: neben dt-profidreieck-web klonen.")
    os.makedirs(ZIEL, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Still, directory="."))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    gut = True
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": CHROME} if os.path.exists(CHROME) else {}))
        for name, breite, farbe in GROESSEN:
            c = b.new_context(viewport={"width": breite, "height": 900}, color_scheme=farbe,
                              device_scale_factor=1.5, service_workers="block")
            s = c.new_page()
            fehler = []
            s.on("pageerror", lambda e: fehler.append(str(e)))
            if was == "monitor":
                s.route("https://api.github.com/**", github)
                s.add_init_script("localStorage.setItem('dtTrafficToken','test')")
            s.goto(f"http://127.0.0.1:{srv.server_port}/{ORDNER[was]}")
            s.wait_for_timeout(2500 if was == "monitor" else 600)
            knopf = s.locator(f'button[data-t="{bereich}"], button[data-t="t-{bereich}"]')
            if not knopf.count():
                namen = s.eval_on_selector_all("button[data-t]", "k => k.map(x => x.dataset.t.replace(/^t-/, ''))")
                sys.exit(f"Bereich „{bereich}“ gibt es nicht. Möglich: {', '.join(namen)}")
            knopf.first.click()
            s.wait_for_timeout(500)
            s.add_style_tag(content="nav,header{position:static!important}")
            bild = f"{ZIEL}/{was}-{bereich}-{name}.png"
            if karte:
                # zuerst Überschriften, sonst gewinnt eine Karte, die den Text nur irgendwo erwähnt
                kopf = s.locator("details:visible > summary, .card:visible > h2, .card:visible > h3", has_text=karte)
                if not kopf.count():
                    sys.exit(f"Keine sichtbare Karte mit der Überschrift „{karte}“ im Bereich {bereich}.")
                k = kopf.first.locator("..")
                k.evaluate("e => { if (e.tagName === 'DETAILS') e.open = true }")
                s.wait_for_timeout(200)
                k.screenshot(path=bild)
            else:
                s.screenshot(path=bild, full_page=True)
            weite = s.evaluate("document.documentElement.scrollWidth")
            ok = not fehler and weite <= breite
            gut = gut and ok
            print("✅" if ok else "❌", name, "· Fehler:", fehler or "keine", f"· Breite {weite} von {breite}", "·", bild)
            c.close()
        b.close()
    srv.shutdown()
    sys.exit(0 if gut else 1)


main(sys.argv[1:])
