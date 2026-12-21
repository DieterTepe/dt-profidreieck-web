# Shorts – Werkzeuge (seit 12.12.2026)

Hochformat 1080 × 1920, 26–32 s, **fast ohne Text** (nur Aufgabe, Zahlen, Ergebnis; am Ende
„Rechenweg im ganzen Video · dt-profidreieck.de“). Musik und Geräusche selbst erzeugt.

## Ablauf je Short

1. `capture.py` – Programm (Testversion, lokale Kopie des Repos) im Handy-Format aufnehmen:
   Playwright, Fenster 432 × 768, Faktor 2,5 → genau 1080 × 1920. Antipp-Kreis wie in den
   großen Videos. Schreibt `cap/*.jpg` und `cap/timeline.json` (Bilder, Haltezeiten, Geräusche,
   Rechtecke für die Hervorhebungen).
2. `make.py` (Dreieck: `cards.py` + `build.py`) – Titelbild (Skizze mit Werten, groß „… = ?“),
   Hervorhebungen (Rest abgedunkelt, goldener Rahmen), Schlussbild, Bildfolge.
3. Rendern: `shortlib.render()` – ffmpeg concat (Standbilder, H.264 veryfast, CRF 18, 30 fps),
   Ton aus `lib/audio_tpl.py`, `loudnorm=I=-16:TP=-1.5`. Rendern dauert nur Sekunden.
4. Short im Chat zeigen → nach Dieters zweiter Freigabe Upload über vidIQ.

- `dreieck345/` – S05 3-4-5-Trick (Kopie des Dreieck-Ablaufs mit 60/80/100, `make.py` mit `shortlib`).
- `strebe/` – S06 Diagonalstrebe (21.12., gleicher Ablauf mit a = 900, b = 1600, γ = 90°).
- `konsole/` – S07 Konsole a-Maß (21.12., Schweißnaht-Ablauf mit Beispiel „konsole“, leeres Feld „Nahtdicke a“ hervorgehoben, Rechenweg 26/27).
- **Upload (seit 21.12.):** Claude kann nicht selbst zu vidIQ hochladen (`storage.googleapis.com` ist gesperrt). Videos in `dt-austausch/videos/` ablegen → Dieter lädt sie herunter und wählt sie im vidIQ-Fenster; Claude ordnet über `vidiq_media_file_info` (Länge) zu, legt den Entwurf an und plant nach Freigabe ein.

## Hinweise

- Pfade in den Skripten zeigen auf `/home/claude/sh/…` und `/home/claude/<repo>/…`
  (Claudes Arbeitsumgebung) – vor Gebrauch anpassen. Logo: `rsvg-convert -w 300 -h 300
  Landigpage_Daten/favicon.svg -o lib/logo.png`.
- Titelbild = erstes Bild des Shorts → YouTube nimmt es als Vorschau; eigene Kachelbilder
  sind für Shorts nicht nötig.
- **Schraube und Passung:** Das Diagramm (Verspannungsdiagramm bzw. Toleranzfeld) ragt bei
  432 px Breite rechts aus seiner Karte (Darstellungsfehler der Programme auf schmalen Handys).
  Deshalb nimmt `viz_desk.py` das Diagramm in größerer Breite auf, `make.py` setzt es ins
  Hochformat-Bild ein.
- Nach dem Aufklappen eines breiten Rechenwegs verrutscht die Seite waagerecht →
  nach `scrollIntoView` immer `scrollTo(0, scrollY)`.
