# YouTube – Arbeitsordner

Stand: 06.12.2026 · Besitzer: Dieter Tepe

Hier liegt alles, was für die YouTube-Videos gebraucht wird: Planung, Drehbücher,
Titel und Beschreibungen in DE/EN/PT, Status.

**Der Ordner ist nicht öffentlich.** Weil sein Name mit `_` beginnt, veröffentlicht
GitHub Pages ihn nicht (wie `_sprachen/`). Er taucht also weder auf dt-profidreieck.de
noch in Suchmaschinen auf.

## Wichtige Regeln

- **Claude filmt selbst:** Das Programm läuft in Claudes Browser (aus dem GitHub-Repo, ohne
  Internet). Ein Skript tippt die Werte ein und macht scharfe Bilder (doppelte Auflösung).
  Dieter muss nichts aufnehmen. Werkzeuge dazu in `werkzeuge/` (siehe unten).
- **In jedem Video wird der Ergebnisbereich mit Rechenweg und Formeln aufgeklappt** und
  lange genug gezeigt, dass man alles lesen kann – das ist das Wichtigste.
- **Ton:** ruhige Hintergrundmusik und leise Bediengeräusche, von Claude selbst erzeugt
  (keine fremden Musikstücke → keine Lizenzfragen). Lautheit −16 LUFS.
- **Freigabe:** Jedes Video schickt Claude zuerst **hier im Chat** (lässt sich auf dem Tablet
  direkt abspielen). Erst nach „freigegeben“ wird es per Pull Request eingebaut; den PR-Link
  bekommt Dieter vor dem Mergen. YouTube-Hochladen braucht eine **zweite Freigabe**.
- **Keine Entwürfe ins Repo** – jede Videodatei bliebe sonst für immer in der Versionsgeschichte.
- **Fertige Videodateien** gehören in den öffentlichen Ordner des Programms, z. B.
  `Dreieck_Daten/videos/`, mit **neuem Dateinamen** (dann merkt Google die Änderung). Die
  alten Videos werden danach gelöscht. Für die Webseite klein halten (ca. 5–10 MB).
- **Ersetzen auf den Webseiten:** Hauptseite (`config.js` **und** `index.html`), Video-Sitemap
  (`sitemap.xml`) und die Videoseite unter `videos/` – mit Länge, Vorschaubild und Datum im JSON-LD.
- **Auf den eigenen Seiten kein eingebettetes YouTube** (lädt Google-Skripte und Cookies);
  höchstens ein einfacher Link „Auf YouTube ansehen“.
- **Bessere Einbindung für Suchmaschinen:** Untertitel-Datei (WebVTT) mit den eingeblendeten
  Texten und Werten, Sprungmarken („Eingabe“, „Ergebnis“, „Rechenweg“), VideoObject im JSON-LD,
  Vorschaubild mit Ergebnis, kurzer Text zum Beispiel auf der Videoseite.
- **Sprachen:** Claude kann das Programm auf EN/PT umstellen → echte Fassungen je Sprache möglich.
- **Beschreibung (YouTube und Videoseite)** enthält immer den Satz
  „Bildschirmaufnahme des Programms, Schnitt mit KI-Unterstützung.“ (EN/PT übersetzt).
  Beim YouTube-Upload „Veränderte Inhalte“ = **Nein** (echte Aufnahme, keine Täuschung).
- **V1/V2 (KI-Videos) bleiben vorerst unverändert**, bis Y01/Y02 sie ersetzen (Entscheidung 25.11.).
- Hochgeladen wird **jedes Video erst nach Dieters Freigabe**; YouTube erst, wenn die Seiten
  in den Suchmaschinen bekannter sind (Entscheidung 25.11.2026).
- Begriffe für Titel und Beschreibung nach der Begriffs-Tabelle in Projekt.md (Abschnitt 4b).

## Ablauf je Video

| Schritt | Was | Wer |
|---|---|---|
| 1. Idee | Inhalt, Ziel-Suchbegriff, Ziel-Seite festlegen | Claude + Dieter |
| 2. Drehbuch | Szenen, Eingabewerte, Texte im Bild | Claude |
| 3. Aufnahme | Programm in Claudes Browser, Skript gibt die Werte ein (`werkzeuge/capture.py`) | Claude |
| 4. Schnitt & Ton | Vorspann, Bildunterschriften, Rechenweg, Abspann, Musik (`werkzeuge/`) | Claude |
| 4b. Freigabe | Video im Chat ansehen, Änderungswünsche, „freigegeben“ | Dieter |
| 5. Webseite | Datei in `…_Daten/videos/`, Videoseite und JSON-LD (Dauer, Poster) anpassen | Claude |
| 6. YouTube | Titel/Beschreibung DE/EN/PT, Playlist, Link zur Startseite, Hochladen nach Freigabe | Claude nach Freigabe |

## Status

| Nr. | Video | Ersetzt | Status |
|---|---|---|---|
| Y01 | Dreieck: Fläche, Winkel, Höhe aus 3 Seiten | V1 (KI, `videos/dreieck-berechnen-demo.html`) | **Freigegeben 25.11.** · Webseite: `Dreieck_Daten/videos/dreieck-aus-3-seiten.mp4` (5,7 MB) auf `videos/dreieck-berechnen-demo.html` + Hauptseite · YouTube: https://youtu.be/-lu2qksggNk (**öffentlich seit 1.12.2026**) |
| Y02 | Dreieck: Knotenblech a = 400, b = 250, γ = 70° → Zeichnung → DXF für CNC (Vollversion) | V2 (KI, `videos/dreieck-dxf-werkstatt.html`) | **Freigegeben 27.11.** · Webseite: `Dreieck_Daten/videos/dreieck-knotenblech-dxf.mp4` (4,7 MB, 1:22) auf `videos/dreieck-dxf-werkstatt.html` + Hauptseite · YouTube: https://youtu.be/oaaQ4LodDWI (**öffentlich seit 3.12.2026**) |
| Y03 | Schraube: VDI 2230, Beispiel „Kombiniert M16 10.9 (axial + Querkraft)“ | `schraube-teaser.mp4` | **Freigegeben 26.11.** · Webseite: `Schraube_Daten/videos/schraube-m16-vdi-2230.mp4` (8,9 MB, 1:33) auf `videos/schraube-vdi-2230.html` + Hauptseite · YouTube: https://youtu.be/c_hOLzBPb5M (**öffentlich seit 5.12.2026**) |
| Y04 | Passung: H7/g6 (Kurzeingabe) und Pressverband H7/s6 | `passung-teaser.mp4` | **Freigegeben 26.11.** · Webseite: `Passung_Daten/videos/passung-h7g6-h7s6.mp4` (8,3 MB, 1:26) auf `videos/passung-iso-286.html` + Hauptseite · YouTube: https://youtu.be/S7Y-1CLh-X4 (privat, öffentlich ab 7.12. 17 Uhr) · Hinweis: im Rechenweg steht bei Schritt 27/32 „— artok“ (Fehler im Programm, behebt Dieter im Quellcode; danach Video neu) |
| Y05 | Schweißnaht: Rohr unter Torsion | `schweissnaht-teaser.mp4` | **Freigegeben 26.11.** · Webseite: `Schweissnaht_Daten/videos/schweissnaht-rohr-torsion.mp4` (9,1 MB, 1:27) auf `videos/schweissnaht-en-1993-1-8.html` + Hauptseite · YouTube: https://youtu.be/m0NBcqhuKdc (privat, öffentlich ab 9.12. 17 Uhr) |

**Wirkung in der Google-Suche (Zwischenstand 6.12., 28 Tage bis 4.12.; Einzelheiten in `Auswertung-SEO.md` im Claude-Projekt):** Die Passung-Videoseite erscheint bereits 52-mal (Ø Platz 39; Suchen wie „h7 toleranz“, „h7 passung“, „welle g6“), die Suchdarstellung „Videos“ zählt 47 Impressionen (2.12.: 21). Bei Google sind fast alle Seiten indexiert; offen sind noch die Passung-Startseite und eine Videoseite (Dieter beantragt sie in der Search Console).

Einzelheiten: [videoliste.md](videoliste.md)

## YouTube-Kanal (seit 29.11.2026)

- Kanal: https://www.youtube.com/@DT-ProfiTools – Brand-Konto unter Dieter.Tepe@live.de (privater Kanal „Dieter Tepe“ bleibt unbenutzt).
- Windsor-Konto **135204** = DT-ProfiTools (121983 = privat, nicht benutzen).
- **Upload:** Windsor `upload_video` ist für diesen Kanal „rate-limited“ (29./30.11.). Ablauf deshalb: Dieter lädt die MP4 von dt-profidreieck.de in der Studio-App als „Privat“ hoch → kopiert die Links → Claude setzt per `update_video_details` Titel, Beschreibung, Tags, Kategorie 28, Sichtbarkeit → Dieter prüft, ob Titel und Vorschaubild zusammenpassen.
- Beschreibungs-Schema: Aufgabe · Ergebnis · Kapitel (0:00, jedes ≥ 10 s) · Testversion-Link · Preis Vollversion · „Bildschirmaufnahme des Programms, Schnitt mit KI-Unterstützung.“ · Impressum/Datenschutz.
- Kanal-Links (seit 1.12.): 1. „Programme kostenlos testen“ → https://dt-profidreieck.de/ (wird unter dem Kanalnamen angezeigt), 2. Impressum, 3. Datenschutz (`datenschutz.html#youtube`-Abschnitt existiert).
- Vorschaubilder: große Kacheln (Dieters Motive, Schrift von Claude vergrößert) seit 1.12. bei allen fünf Videos eingesetzt. Die Kachel-Dateien lagen nur in Claudes Arbeitsumgebung und sind nicht mehr vorhanden (jede Chat-Umgebung startet irgendwann neu). Öffentlich abrufbar sind sie auf YouTube: `https://i.ytimg.com/vi/<Video-ID>/maxresdefault.jpg`.
- Bilder: Kanalbild = Webseiten-Logo (800 × 800), Banner 2560 × 1440 (Schrift im sicheren Bereich 1546 × 423).
- Veröffentlichung: 1./3./5./7./9.12.2026 je 17 Uhr (Y01 → Y05), Claude schaltet per geplanter Aufgabe um.

### Neue Konnektoren (seit 2.12.2026, alle gratis)

- **vidIQ** – verbunden mit dem Kanal **DT-ProfiTools** (@dt-profitools, Kanal-ID `UC2j7sAgiFZ6Grwemm2v0EGQ`), nicht mit dem privaten Kanal. Für YouTube-Zahlen (Aufrufe, Abonnenten), YouTube-Suchbegriffe, Themenideen, Titel/Vorschaubild bewerten.
  - Gratis 150 Credits/Monat (neu am 2. jedes Monats), Recherche meist 5 Credits → sparsam. Kanal-Zahlen und Kontostand kosten nichts.
  - Stand 2.12.: 1 öffentliches Video, 22 Aufrufe, 2 Abonnenten. **Stand 6.12.: 3 öffentliche Videos, 161 Aufrufe, 6 Abonnenten.** Erste richtige Auswertung ab 9.12. (alle fünf öffentlich).
  - Änderungen am Kanal (Titel, Beschreibung, Sichtbarkeit) weiter über **Windsor 135204**; über vidIQ nur nach ausdrücklicher Freigabe.
  - **Upload über vidIQ funktioniert (seit 4.12.):** Dieter lädt die MP4 im vidIQ-Upload-Fenster im Chat hoch („Use uploaded in chat“), Claude legt per `vidiq_social_post_draft_create` den YouTube-Beitrag an und veröffentlicht nach Freigabe (`vidiq_social_post_publish`). Gratis 3 YouTube-Uploads/Tag, Neustart 8 Uhr Lissabon. Claudes Umgebung erreicht den vidIQ-Speicher nicht direkt. Vorschaubild austauschen (`update_video_thumbnail`) noch nicht getestet.

### Playlists (seit 5.12.2026)

Jede Playlist beginnt mit einem nicht gelisteten 9-s-Intro (Titelbild, weil YouTube keine eigenen Playlist-Bilder erlaubt). Neue Videos per Windsor `add_video_to_playlist` (Konto 135204) in die Programm-Playlist **und** die Gesamtübersicht.

| Playlist | ID | Intro | Videos |
|---|---|---|---|
| DT-ProfiTools – Gesamtübersicht | PLW1ZJUBWZ5e4 | 7BqKV_L4XbE | Y01–Y05 |
| DT-ProfiDreieck – Dreieck berechnen mit Rechenweg | PLXY47RaN93hI | WXRh6INhzeQ | Y01, Y02 |
| DT-ProfiSchraube – Schraubenberechnung nach VDI 2230 | PLHjXzJkUqYRQ | ris0B24ffy0 | Y03 |
| DT-ProfiPassung – Passungen nach ISO 286 | PLXkTbNVo_IZQ | 1NaJ-NbbZ90 | Y04 |
| DT-ProfiSchweißnaht – Schweißnaht nach EN 1993-1-8 | PLC8qaC_yXNMM | AUz4i_bysVk | Y05 |
| Eigene Videos (öffentlich, vor privaten Inhalten auf „Privat“) | PLfRJ5abEEqwQ | gywt_Y1QWsI | – |

Intro-Werkzeug: lag nur in Claudes Arbeitsumgebung (`/home/claude/intro/intro.py`, nicht mehr vorhanden; bei Bedarf neu bauen: Bild 16:9 mit dunklem Rand, langsamer Zoom, Musik, Textzeile). Achtung App: „Speichern“ legt ein Video zusätzlich in die zuletzt benutzte Playlist – danach prüfen.
- **Canva** (Gratis-Konto) – Bilder für Vorschaubilder, Pinterest-Pins und LinkedIn. Nur nach Freigabe verwenden. „Größe ändern“ nur im Bezahl-Tarif.
- **Typefully** (Gratis, 10 Beiträge/Monat) – verbunden mit Dieters LinkedIn-Profil. Für Beiträge wie „YouTube-Kanal ist online“ oder je Video ein Fachbeitrag mit Link: Claude legt einen Entwurf an, veröffentlicht nur nach Freigabe.
- Details: Projekt.md (Abschnitt 3) im Claude-Projekt „Überarbeiten“.


## Vorhandene Videos (Stand 27.11.2026)

| Datei | Größe | Verwendet auf | Bemerkung |
|---|---|---|---|
| ~~`Dreieck_Daten/videos/V1.mp4`~~ | – | – | gelöscht 25.11., ersetzt durch Y01 |
| ~~`Dreieck_Daten/videos/V2.mp4`~~ | – | – | gelöscht 27.11., ersetzt durch Y02 |
| ~~`Dreieck_Daten/videos/V3.mp4` … `V8.mp4`~~ | – | – | von Dieter am 1.12. gelöscht (ungenutzt) |
| ~~`Schraube_Daten/videos/schraube-teaser.mp4`~~ | – | – | gelöscht 26.11., ersetzt durch Y03 |
| ~~`Passung_Daten/videos/passung-teaser.mp4`~~ | – | – | gelöscht 26.11., ersetzt durch Y04 |
| ~~`Schweissnaht_Daten/videos/schweissnaht-teaser.mp4`~~ | – | – | gelöscht 26.11., ersetzt durch Y05 |

## Werkzeuge (`werkzeuge/`)

Skripte, mit denen Y01 entstanden ist (Python + Playwright + ffmpeg, laufen in Claudes Umgebung).
Für ein neues Video kopieren und anpassen.

| Datei | Aufgabe |
|---|---|
| `capture.py` | Programm öffnen, Werte über den Assistenten eingeben, Bildschirmfotos (2×), Rechenweg und Zeichnung |
| `tiles.py` | Lage der Ergebnis-Kacheln für die Hervorhebungen |
| `cards.py` | Vorspann, Aufgaben-Karte, Abspann als Ebenen (HTML → PNG) |
| `render.py` | Szenen zusammensetzen (Kamera, Bildunterschriften, Übergänge) → je Szene eine MP4 |
| `audio.py` | Hintergrundmusik und Geräusche erzeugen |

Y05: angepasste Fassung in `werkzeuge/y05/` (Beispiel laden, Bereiche aufklappen, Ergebnis, Nahtbild, „Rechenweg im Detail“ mit 7 Stationen).

Y03: Fassung in `werkzeuge/y03/` (Beispiel laden, Bereiche, Ergebnis kurz, Visualisierung mit Kamerafahrt, Rechenweg mit 8 Stationen).

Y04: Fassung in `werkzeuge/y04/` (zwei Teile, Kamerafahrten innerhalb eines Bildes, Rechenweg mit hohem Browserfenster aufnehmen).

Y02: Fassung in `werkzeuge/y02/` (Vollversion lokal, Assistent, Zeichnung ohne Hilfslinien, DXF-Export; `cad.py` zeichnet die DXF-Vorschau aus der heruntergeladenen Datei mit ezdxf, `vtt.py` erzeugt die Untertitel aus den Szenen).

Zusammenfügen: `ffmpeg -f concat -safe 0 -i list.txt -c copy` und Ton mit `loudnorm=I=-16:TP=-1.5`.

## Ordner-Inhalt

- `README.md` – diese Übersicht (Regeln, Ablauf, Status)
- `videoliste.md` – Inhalt, Ziel-Suchbegriffe und Ziel-Seite je Video
- `werkzeuge/` – Skripte zum Filmen, Schneiden und für den Ton
- später je Video eine Datei `Y01-….md` mit Drehbuch, Titeln und Beschreibungen DE/EN/PT
