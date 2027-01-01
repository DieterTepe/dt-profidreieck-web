# Pinterest – Arbeitsordner

Stand: 01.01.2027 · Besitzer: Dieter Tepe

**Dies ist die einzige Stelle für die ausführlichen Pinterest-Angaben und -Regeln.** `Projekt.md`
im Claude-Projekt „Überarbeiten“ enthält nur eine Kurzfassung und verweist hierher. Zahlen der Pins
(Impressionen, Klicks, Speicherungen) stehen je Woche in `Auswertung-Pinterest.md` (Claude-Projekt) und
je Tag in `dt-daten/daten/pinterest.json`.

Der Ordner wird von GitHub Pages nicht veröffentlicht (Name beginnt mit `_`).

## Für den Chat „Pinterest“ (Einstieg, Stand 1.1.2027)

Seit 1.1.2027 läuft Pinterest in einem neuen Chat mit demselben Namen „Pinterest“; der alte ist abgeschlossen,
an ihm hängen keine geplanten Aufgaben.

- **Aufgabe:** alles zu Pinterest: Fragen beantworten, Zahlen erklären, neue Pins vorbereiten und nach Freigabe
  anlegen, diese Datei pflegen. Die große Auswertung macht der Hauptchat.
- **Lesen:** `Projekt.md` (immer), diese Datei, `Auswertung-Pinterest.md`. Mehr nur bei Bedarf.
- **Stand:** 16 Pins online, alle geprüft, nichts offen. Die Montags-Aufgabe läuft in einem eigenen Chat und
  schreibt Dieter dort; das Ergebnis steht immer in `Auswertung-Pinterest.md`.
- **★ Nicht doppelt machen** (Dieters Wunsch 1.1.2027): Zahlen holen, Wochentabelle schreiben und die Pinterest-Grafiken
  im Dashboard erneuern macht **jeden Montag die geplante Aufgabe** allein. Die Beurteilung auf der Karte schreibt der
  **Hauptchat** bei den Auswertungen. Dieser Chat macht beides nicht von sich aus und legt keine eigene geplante Aufgabe an.
  Fragt Dieter nach den Zahlen, zuerst in `dt-daten/daten/pinterest.json` nach `stand` sehen: ist er von heute, diese
  Zahlen nehmen; neu abrufen nur, wenn Dieter frischere haben will.
- **Als Nächstes:** Große Auswertung ~11.1. (Hauptchat), danach mit Dieter entscheiden, ob weitere Pins sinnvoll
  sind. Bis dahin keine neuen Pins vorschlagen. ~März 2027: Videos in anderen Sprachen neu prüfen.
- **Ablauf für neue Pins:** Plan mit Texten und Bild im Chat zeigen → Dieters Freigabe → Bild per Pull Request nach
  `Landigpage_Daten/pins/` und warten, bis es online ist → Pin über Windsor anlegen (`create_pin`) → `pins.json`,
  Liste `PINS` im Dashboard und `PINS` im Skript in `dt-daten` ergänzen → Dieter prüft den Pin in der App.

## Pinnwand

- **Name:** „Berechnungen für Werkstatt & Konstruktion“ (öffentlich)
- **Pinnwand-ID:** 696369229823029992
- **Konto:** dieter2136 – Profil https://www.pinterest.com/dieter2136/ – **seit 17.12.2026
  Unternehmenskonto, Profilname „DT-ProfiTools“** (kostenlos umgewandelt; Pins, Pinnwand und Follower
  unverändert). Nötig, weil Pinterest Statistiken nur für Unternehmenskonten herausgibt: Vorher
  lieferte Windsor für alle 16 Pins (7.–17.12.) überall 0 = „keine Daten“. Statistik zählt ab 17.12.
  **Nicht zurück in ein persönliches Konto umwandeln** (sonst wieder keine Zahlen, Verlauf kann verloren gehen).
- **★ Profil vervollständigt am 1.1.2027** (Dieter mit dem Chat für allgemeine Fragen), damit das Konto vollständig und
  vertrauenswürdig aussieht:
  - **Webseite `dt-profidreieck.de` bestätigt** (Pinterest: „Verbunden“, 12:48 Uhr) über den unsichtbaren Meta-Tag
    `p:domain_verify` in `index.html`, `en/` und `pt/` (PR #249). **Den Tag nie löschen**, sonst kann die Bestätigung
    verloren gehen. Die Startseiten auf `dietertepe.github.io` sind nicht bestätigt; die Pins dorthin funktionieren trotzdem.
  - **Kurzinfo** eingetragen (vorher leer): „Berechnungsprogramme für Werkstatt & Konstruktion: Dreieck, Schraube (VDI 2230),
    Passung (ISO 286), Schweißnaht. Mit vollständigem Rechenweg. Kostenlos testen.“
  - **Profilbild:** nur das Logo (`profilbild-logo.png` hier im Ordner; Reserve `profilbild-logo-mit-name.png`). Das alte
    Bild war im Kreis abgeschnitten.
  - Geprüft: „Privates Profil“ und „Datenschutz bei Suchvorgängen“ sind beide aus, so soll es bleiben.
  - Einstellungen: https://de.pinterest.com/settings/edit-profile und https://de.pinterest.com/settings/claim
  - **Für Auswertungen:** Zahlen vor und nach dem 1.1.2027 getrennt ansehen. Ein plötzlicher Sprung ist nicht zu erwarten.
- **Zugriff für Claude:** Windsor.ai, Konnektor `pinterest_organic` (ab 19.12.2026 im Gratis-Tarif –
  die einzige Windsor-Verbindung; nach der Umwandlung am 17.12. neu verbunden, Windsor meldet `BUSINESS`).
  Aktionen `create_board`, `create_pin`; Zahlen über `get_data` (`pin_impression`, `pin_save`,
  `pin_click`, `pin_outbound_click`, je `date` und `pin_id`). Vor dem Anlegen mit `get_connectors`
  prüfen, ob verbunden. vidIQ kennt Pinterest nicht (geprüft 1.1.2027).
- **Zahlen kommen automatisch:** geplante Claude-Aufgabe „Pinterest-Zahlen holen (jeden Montag)“, 7:36 Uhr
  Lissabon, seit 1.1.2027. Sie fragt die letzten 35 Tage ab und trägt sie ein (ältere Tage liefert Windsor auch
  im Gratis-Tarif, geprüft 1.1.2027). Ablauf und Skript: README in `dt-daten`, Abschnitt „Pinterest“.
- **16 Pins** – je Programm (Dreieck, Schraube, Passung, Schweißnaht) vier:
  Deutsch → Startseite, Englisch → `/en/`, Video → Videoseite (deutsch), Portugiesisch → `/pt/`.
  - 12 Pins (DE, EN, Video) seit 7.12. vormittags, von Dieter in der App geprüft.
  - 4 PT-Pins seit 7.12. nachmittags, Texte von Dieters Frau gegengelesen.
  - Test-Pin Dreieck DE: https://www.pinterest.com/pin/696369161184413624/
- **★ Pinterest zählt 21 Pins statt 16 – kein Fehler** (angesehen am 1.1.2027 auf Dieters Screenshots): 16 Originale,
  4 weitere auf der Pinnwand (zählt deshalb 20) und 1 unter „Nicht sortierte Ideen“ („Quick Saves“, Dreieck DE).
  Die zusätzlichen sind sehr wahrscheinlich eigene Pins, die Dieter sich selbst gemerkt hat: Passung PT ist in der
  Vorschau doppelt zu sehen, die ganze Pinnwand wurde nicht geprüft. **So lassen, nichts löschen:** Original und Kopie sehen gleich aus,
  sonst geht leicht ein Original samt Zahlen verloren. Windsor und die Auswertung zählen nur die 16 Originale.
- **Kurzinfo bei Windsor** (`account_about`) war am 1.1.2027, 12:57 Uhr noch leer, im Profil steht sie (Screenshot 12:59 Uhr).
  Windsor hinkt nur hinterher, nicht neu eintragen.
- **Alle Pin-IDs, Titel, Beschreibungen, Alt-Texte und Ziel-Links:** `pins.json` (hier im Ordner).
- **Alle Pins zum Antippen:** Projekt-Dashboard → Bereich „📌 Pins“.
- **Auswertung mit Grafik** (seit 1.1.2027, Dieters Wunsch): ganz unten im selben Bereich, zum Aufklappen. Erzeugt `_dashboard/grafik.py` aus `dt-daten/daten/pinterest.json` (dt-daten neben diesem Repo klonen); die Beurteilung steht oben im Skript (`PIN_KURZ`, `PIN_URTEIL`, `PIN_AUFFAELLIG`, `PIN_VORSCHLAG`, Datum `PIN_URTEIL_AM`). Nie von Hand im Dashboard ändern.

## Dateien

- `pins.json` – alle 16 Pins mit Titel, Beschreibung, Alt-Text, Ziel-Link, Bilddatei, Pin-ID und Status.
- **Bilder:** `Landigpage_Daten/pins/` → `https://dt-profidreieck.de/Landigpage_Daten/pins/<datei>.jpg`
  (1000 × 1500, JPG < 300 KB; nicht verlinkt, nicht in der Sitemap, **nicht unter `/werkzeuge/`**,
  weil robots.txt das sperrt). Dateinamen `pin-<programm>-<de|en|video|pt>.jpg`.
- `cap.py`, `cap2.py` – Programmbilder im eigenen Browser aufnehmen (Testversionen lokal aus den
  Repos, DE und `?lang=en`).
- `cap_pt.py` – dasselbe für Portugiesisch (`?lang=pt`).
- `build.py`, `build_pt.py` – bauen die Pin-Bilder (Logo, Schrift weiß/türkis/gold, echtes
  Programmbild, Ergebnis, Knopf). Pfade auf Claudes Arbeitsumgebung anpassen; die Umgebung wird
  zurückgesetzt, deshalb Ergebnisse immer ins Repo.

## Regeln

- Zahlen und Formeln nur aus den **echten Rechenbeispielen** der Startseiten und Videos.
- Bilder 1000 × 1500, JPG < 300 KB, per Pull Request nach `Landigpage_Daten/pins/`.
- Nur echte Programmbilder, **keine KI**. Hat ein Bild doch KI-Anteile, kommt
  „Bild mit KI-Unterstützung erstellt.“ in die Beschreibung.
- Ziel-Links ohne Tracking-Zusätze.
- Pinnwand und **jeder Pin nur nach Dieters ausdrücklicher Freigabe**.
- Ändern sich Programmbeispiele, auch die betroffenen Pins prüfen.
- Begriffe für Titel und Beschreibung: Begriffs-Tabelle in `Auswertung-SEO-2.md`.

## Neue Pins ins Dashboard

Im Projekt-Dashboard (`werkzeuge/p-50420e5358/index.html`) die Liste `PINS` im Skript ergänzen:
`[Pin-ID, Kurzname, Ziel-Link, Bilddatei, Titel]`. Die Gruppe ergibt sich aus dem Dateinamen
(`pin-dreieck-…`, `pin-schraube-…`, `pin-passung-…`, `pin-schweissnaht-…`); neue Gruppen in
`GRUPPEN` eintragen. Neue Pins auch in `PINS` in `dt-daten/scripts/pinterest_eintragen.py` ergänzen,
sonst lehnt das Skript den nächsten Abruf ab. Die Anzahl zeigt das Dashboard automatisch. Die Vorschaubilder lädt das Dashboard direkt von dt-profidreieck.de (`../../Landigpage_Daten/pins/<datei>.jpg`).

## Entscheidungen (Pinterest)

- **7.12.:** eine Pinnwand „Berechnungen für Werkstatt & Konstruktion“ (kurzer Name statt
  „DT-ProfiTools – …“, Claude durfte entscheiden); je Programm DE → Startseite, EN → `/en/`,
  Video → Videoseite; Pin-Bilder mit Python statt Canva, nur echte Programmbilder; erst ein
  Test-Pin, nach Dieters OK die übrigen 11. Nach Dieters Prüfung ersetzt der Dashboard-Bereich
  „📌 Pins“ die frühere Prüfliste (alle Pins zum Antippen, ohne Haken).
- **7.12. nachmittags – Portugiesisch** (viele Besucher aus Brasilien): je Programm ein PT-Pin →
  `/pt/`-Startseite, gleicher Stil, Bilder mit `?lang=pt`; Plan, Bilder und Anlegen in einem
  Schritt freigegeben („komplett frei“), ohne Test-Pin. **Keine PT-Video-Pins**, weil die
  Videoseiten nur Deutsch sind.
- **9.12. – Videos vorerst nur auf Deutsch** (Dieters Entscheidung, Gründe in
  `Entscheidungen.md`): keine EN/PT-Fassungen der Videos, deshalb auch **keine EN/PT-Video-Pins**.
  Neu prüfen frühestens nach der Auswertung im März 2027.
