# YouTube – Arbeitsordner

Stand: 07.12.2026 (neu geordnet) · Besitzer: Dieter Tepe

Hier liegt alles, was für die YouTube-Videos gebraucht wird: Regeln, Ablauf, Dateien, Playlists,
Werkzeuge. **Dies ist die einzige Stelle für die ausführlichen YouTube-Regeln** – `Projekt.md`
im Claude-Projekt „Überarbeiten“ enthält nur eine Kurzfassung und verweist hierher.

**Was woanders steht (nicht hier doppeln):**
- Videoseiten-Adressen, YouTube-Links und Veröffentlichungs-Status je Video, Kanal-Adresse,
  Windsor-Konten und alle Konnektoren: `Webseiten.md` und `Zugaenge.md`.
- Zahlen (Aufrufe, Abonnenten, Google-Treffer der Videoseiten) und Begriffs-Tabelle für Titel
  und Beschreibungen: `Auswertung-SEO-2.md`.
- Was wann erledigt wurde: aktuelle Verlaufsdatei und Archive (Namen: Tabelle in `Projekt.md`).

**Der Ordner ist nicht öffentlich.** Weil sein Name mit `_` beginnt, veröffentlicht
GitHub Pages ihn nicht (wie `_sprachen/`). Er taucht also weder auf dt-profidreieck.de
noch in Suchmaschinen auf.

## Wichtige Regeln

- **Ergebnis zuerst (21.12., Dieters Entscheidung):** Jedes neue Video und jeder neue Short zeigt in den
  **ersten 5 Sekunden das fertige Ergebnis**, danach Eingabe und Rechenweg. Grund: Bei Y01–Y05 war nach
  10–15 s die Hälfte der Zuschauer weg (Kurven: Dashboard → Zahlen → „▶️ YouTube“). S06/S07 waren da schon
  fertig und eingeplant; vorhandene Videos bleiben vorerst. Wirkung bei jeder Auswertung an der Kurve prüfen.
- **Frühes Abspringen: lange beobachten, nichts umbauen (21.12., Dieters Entscheidung).** Y01–Y05 bleiben, wie sie
  sind. Unsere Videos sind Spezialthemen mit kleinem Fachpublikum und werden **nicht an Standardvideos gemessen**,
  nur an den eigenen früheren Zahlen. Dieters Vermutung: Viele kommen mit falscher Vorstellung und gehen gleich
  wieder, die Richtigen bleiben (22–33 % bis zum Ende).
  - **Zahlen dazu** (vidIQ, lange Videos samt Intros, 29.11.–20.12., aktive Aufrufe / Ø Dauer / Ø angesehen):
    Startseite und Abo-Feed 65 / 40 s / 49 % · Kanalseite 41 / 34 s / 45 % · Playlists 62 / 31 s / 52 % (mit Intros) ·
    YouTube-Suche 12 von 48 Aufrufen / 22 s / 26 % · externe Links 82 / 15 s / 24 %, davon Android-System 28 (15 s),
    Claude-App 23 (7 s), WhatsApp 9 (45 s), GitHub 6, Chrome 6, Rest 6. Die Links sind außer WhatsApp vermutlich meist
    Dieters eigene Kontrollen und drücken die Kurve. Für einen Beweis sind die Zahlen zu klein.
  - **Bei jeder großen Auswertung:** Ø Dauer nach Herkunft ansehen (Suche und Startseite getrennt von externen
    Links) und hier vergleichen. Die Zuschauerkurve selbst lässt sich nicht nach Herkunft trennen. Weitere
    Abfragen, die funktionieren (Abonnenten/Fremde, Geräte, Suchbegriffe): `claude/vidIQ.md` Abschnitt 3.
  - **Möglicher Test an einem Video** (Y03: Titelkarte im Studio-Editor wegschneiden, Link und Aufrufe bleiben):
    grundsätzlich in Ordnung, aber erst mit deutlich mehr Daten (Claudes Vorschlag: frühestens ~März 2027) und nur nach Dieters Freigabe.
- **Claude filmt selbst:** Das Programm läuft in Claudes Browser (aus dem GitHub-Repo, ohne
  Internet). Ein Skript tippt die Werte ein und macht scharfe Bilder (doppelte Auflösung).
  Dieter muss nichts aufnehmen. Werkzeuge in `werkzeuge/` (je Video ein Unterordner y01–y05).
  Lange Rechenwege mit **hohem Browserfenster** aufnehmen, sonst kann das Bild beim
  Zusammensetzen verrutschen.
- **Vollversion nur lokal:** Für Funktionen, die in der Testversion gesperrt sind (z. B.
  DXF-Export), legt Dieter die Vollversion in den Projekt-Ordner. Claude nutzt sie nur in der
  eigenen Umgebung für die Aufnahme – **nie ins Repo, nie veröffentlichen**, Lizenz nicht
  umgehen (Aktivierungsdialog mit „Später“ schließen), danach lokal löschen.
- **In jedem Video wird der Ergebnisbereich mit Rechenweg und Formeln aufgeklappt** und
  lange genug gezeigt, dass man alles lesen kann – das ist das Wichtigste.
- **Ton:** ruhige Hintergrundmusik und leise Bediengeräusche, von Claude selbst erzeugt
  (keine fremden Musikstücke → keine Lizenzfragen). Lautheit −16 LUFS.
- **Freigabe:** Jedes Video schickt Claude zuerst **im Chat** (lässt sich auf dem Tablet
  direkt abspielen). Erst nach „freigegeben“ wird es per Pull Request eingebaut; Dieter erlaubt
  bei freigegebenen Videos meist direktes Mergen („freigegeben und mergen“). YouTube braucht
  eine **zweite Freigabe**.
- **Keine Entwürfe ins Repo** – jede Videodatei bliebe sonst für immer in der Versionsgeschichte.
- **Fertige Videodateien** gehören in den öffentlichen Ordner des Programms, z. B.
  `Dreieck_Daten/videos/`, mit **neuem Dateinamen** (dann merkt Google die Änderung), klein
  (ca. 5–10 MB). Die alten Videos danach löschen.
- **Ersetzen auf den Webseiten:** `config.js` **und** `index.html` der Hauptseite (danach
  `python3 _sprachen/sprachen.py`, neue Texte in `_sprachen/uebersetzungen.json`), Video-Sitemap
  (`sitemap.xml`), die Videoseite unter `videos/` (Länge, Vorschaubild, Datum im JSON-LD) und die
  Link-Texte auf den anderen Videoseiten. **Die Adresse der Videoseite bleibt gleich.**
- **Auf den eigenen Seiten kein eingebettetes YouTube** (lädt Google-Skripte und Cookies);
  höchstens ein einfacher Link „Auf YouTube ansehen“.
- **Einbindung für Suchmaschinen:** Untertitel-Datei `….de.vtt` mit den eingeblendeten Texten
  und Werten, Kapitel-Datei `….kapitel.vtt` plus Kapitel-Links `?t=…` auf der Videoseite,
  `VideoObject` mit `hasPart`-Clips im JSON-LD, Vorschaubild mit Ergebnis, kurzer Text zum
  Beispiel auf der Videoseite.
- **Nach dem Einbau:** Videoseite in der Search Console zur Indexierung beantragen (Bing läuft
  automatisch über IndexNow).
- **Sprachen:** **Vorerst nur Deutsch** (Dieters Entscheidung 9.12., Gründe in
  `Entscheidungen.md`): keine EN/PT-Fassungen der vorhandenen Videos. Technisch ginge es (Programm per
  `?lang=` umstellen, dann auch Datenschutz-Hinweis auf Englisch). Später eher längere Videos mit
  gesprochener Erklärung, dann mit eigener Sprachfassung; neu prüfen frühestens März 2027.
  Shorts nur Deutsch oder möglichst ohne Text (Aufgabe, Zahlen, Ergebnis).
- **Beschreibung (YouTube und Videoseite)** enthält immer den Satz
  „Bildschirmaufnahme des Programms, Schnitt mit KI-Unterstützung.“ (EN/PT übersetzt).
  Beim YouTube-Upload „Veränderte Inhalte“ = **Nein** (echte Aufnahme, keine Täuschung).
- Hochgeladen bzw. veröffentlicht wird **jedes Video erst nach Dieters Freigabe**.
- Begriffe für Titel und Beschreibung nach der Begriffs-Tabelle in `Auswertung-SEO-2.md`.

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

## Dateien je Video

Videoseite, YouTube-Link und Status stehen in `Webseiten.md` (Abschnitt 1). Inhalt, Ziel-Suchbegriffe
und Ziel-Seite je Video: [videoliste.md](videoliste.md).

| Nr. | Video | Ersetzt | Datei auf der Webseite | Werkzeuge |
|---|---|---|---|---|
| Y01 | Dreieck: Fläche, Winkel, Höhe aus 3 Seiten | V1 (KI) | `Dreieck_Daten/videos/dreieck-aus-3-seiten.mp4` (5,7 MB, 1:12) | `werkzeuge/` |
| Y02 | Dreieck: Knotenblech a = 400, b = 250, γ = 70° → Zeichnung → DXF für CNC (Vollversion) | V2 (KI) | `Dreieck_Daten/videos/dreieck-knotenblech-dxf.mp4` (4,7 MB, 1:22) | `werkzeuge/y02/` |
| Y03 | Schraube: VDI 2230, Beispiel „Kombiniert M16 10.9 (axial + Querkraft)“ | `schraube-teaser.mp4` | `Schraube_Daten/videos/schraube-m16-vdi-2230.mp4` (8,9 MB, 1:33) | `werkzeuge/y03/` |
| Y04 | Passung: H7/g6 (Kurzeingabe) und Pressverband H7/s6 | `passung-teaser.mp4` | `Passung_Daten/videos/passung-h7g6-h7s6.mp4` (8,3 MB, 1:26) | `werkzeuge/y04/` |
| Y05 | Schweißnaht: Rohr unter Torsion | `schweissnaht-teaser.mp4` | `Schweissnaht_Daten/videos/schweissnaht-rohr-torsion.mp4` (9,1 MB, 1:27) | `werkzeuge/y05/` |

**Große Videos** (Planung: `claude/GrosseVideo.md`; Dateien, Beschreibung und Kacheln privat in
`dt-austausch/langfristig/avatar/endfassung/`, wegen des Avatars nie in dieses Repo):

| Nr. | Video | YouTube | Stand |
|---|---|---|---|
| G01 | Startvideo „Wie heiß muss die Nabe sein? Passung, Schraube & Schweißnaht berechnen“, 7:17 | xwJIlyPtDms | **öffentlich seit 30.12., 10:27 Uhr**; Untertitel EN und PT-BR (seit 31.12., 10:23 Uhr die neuen `.ytt`), Playlist Gesamtübersicht |
| G02 | Passungs-Video „Warum braucht dieses Zahnrad keine Passfeder? Pressverband berechnen“ (Schrumpfpassung 60 H7/s6), 7:18 | U0W7bW3jp2U | **seit 2.1.2027 als „Privat“ hochgeladen**, Dieter prüft Untertitel und Bild. Öffentlich am **6.1.2027** mit seinem Ja. Ablauf: `claude/Youtubechat.md` |

**Ablauf bei einem großen Video (so am 30.12. gemacht):**
1. Claude lädt Video und Kachel selbst aus `dt-austausch` zu vidIQ (geht seit 30.12. abends, siehe „Upload über vidIQ“;
   am 30.12. morgens noch von Dieter im vidIQ-Fenster). Claude legt den Entwurf an
   (Kachel, Kategorie 28 und „Veränderte Inhalte: Ja“ setzt vidIQ gleich mit) und lädt nach Freigabe als **Privat** hoch.
2. Dieter in YouTube Studio **im Browser** (die App kann keine Untertitel; Adresse in Chrome einfügen, nicht antippen):
   `studio.youtube.com/video/<ID>/translations` → Videosprache Deutsch → Sprache hinzufügen → Englisch → nach unten zu
   „Untertitel“ → manuell → Datei hochladen → **Mit Zeitangabe** → `.ytt` (bis 31.12. `.vtt`) → Veröffentlichen; dann Portugiesisch (Brasilien).
   Den Text dort nicht ändern, sonst geht die Lage der Schrift verloren.
3. `studio.youtube.com/video/<ID>/edit`: nicht speziell für Kinder · Playlist · bezahlte Werbung Nein ·
   **„Verwendung von KI“ steht auf Ja** (so heißt „Veränderte Inhalte“ seit Ende 2026 in Studio; unter „Mehr anzeigen“) ·
   Remixe nicht erlauben (Gesicht und Stimme) · Sprache von Titel und Beschreibung Deutsch · **Speichern**.
4. Dieter sieht Untertitel am Tablet, am Handy und am Fernseher an, dann „öffentlich“ (Claude, `vidiq_update_video`), Kommentar anpinnen.

**★ KI-Hinweis in der Beschreibung je Video prüfen:** Im Startvideo spricht Dieter selbst. Ab dem Passungs-Video (G02) kommt die Stimme aus der
Stimm-Vorlage, mit KI aus seinen eigenen Aufnahmen erzeugt. „Ich spreche selbst“ darf dort nicht stehen (Vorschlag: `claude/Youtubechat.md` Abschnitt 4).

**Untertitel mit Lage funktionieren** (geprüft 30.12. auf Tablet und Handy): `.vtt` mit `line:70%`/`77%` steht über dem festen deutschen Text.
**★ Regel für alle großen Videos** (Dieter, 31.12.): Der Untertitel steht **frei direkt über** dem deutschen Text, an der Unterkante verankert, Format `.ytt`. Vorher (30.12.) sollte er den deutschen Text überdecken; die Probe auf YouTube zeigte, dass das nur im Browser klappt, nicht in der Handy-App und am Fernseher. **Geprüft am 31.12.** am privaten Testvideo (seitdem gelöscht): an Handy und Fernseher überall frei. Regel, Begründung und genaue Anleitung: `claude/GrosseVideo.md` Abschnitt 12. Seit 31.12. gilt das **auch im Startvideo**: Dieter hat dort nur die Untertitel getauscht (Sprache antippen → alten Untertitel löschen → `.ytt` hochladen), Video, Link und Aufrufe bleiben; von Dieter angesehen, bleibt so. **Ab dem nächsten Video zusätzlich andere Farben** (Dieters Wunsch, Einzelheiten ebenda). Beim Hochladen in Schritt 2 dann `.ytt` statt `.vtt`; Dieter sieht jedes neue Video an, solange es „Privat“ ist (Schritt 4), auch am Fernseher.

**Shorts** (Hochformat, fast ohne Text, nur auf YouTube, nicht auf der Webseite; Werkzeuge `werkzeuge/shorts/`):

| Nr. | Short | YouTube | online ab | Verweis |
|---|---|---|---|---|
| S01 | Dreieck: fehlende Seite und Fläche (a = 400, b = 250, γ = 70°), 32 s | jFFqcy38EOM | 12.12., 17 Uhr | Y02 |
| S02 | Schraube M16 10.9 in 30 Sekunden, 32 s | HVpd2_tB-uY | 13.12., 17 Uhr | Y03 |
| S03 | Passung H7/g6 in 5 Sekunden, 26 s | wl7gzg3bx_o | 14.12., 17 Uhr | Y04 |
| S04 | Schweißnaht am Rohr – Torsion, 31 s | wv-12RGkYvE | 15.12., 17 Uhr | Y05 |
| S05 | Rechter Winkel ohne Winkelmesser? 3-4-5 nachgerechnet (60/80/100 → γ = 90°), 31 s | sCSsrqrUu_o | 16.12., 17 Uhr | Y01 |
| S06 | Diagonalstrebe: Länge und Sägewinkel berechnen (a = 900, b = 1600, γ = 90° → c = 1835,76 mm, α = 29,36°), 32 s | kbBLpj4RPxI | 23.12., 17 Uhr ✓ online | Y01 |
| S07 | Kehlnaht an der Konsole: Welches a-Maß reicht? (I 100 × 200, S355, M = 35 kNm, Q = 40 kN → a_erf 2,5 → a = 3 mm, η = 0,842), 30 s | IHVNS_rie8U | 26.12., 17 Uhr ✓ online | Y05 |

- Shorts stehen in der Programm-Playlist und in der Gesamtübersicht. Hochgeladen über vidIQ
  mit Termin (bis dahin privat, YouTube schaltet selbst öffentlich).
- **Nach jedem Upload über vidIQ:** vidIQ setzt die **Zielgruppe** nicht → Dieter stellt in der
  Studio-App „Nein, nicht speziell für Kinder“ ein (sonst Einschränkungen bei Kommentaren/Empfehlungen).
  Vorschaubild bei Shorts optional in der App wählen (Dieter nahm das Schlussbild mit Ergebnis).
- **Danach bei jedem Short noch zwei Schritte (Dieter, Studio-App bzw. YouTube-App):**
  1. **„Ähnliches Video“** auswählen und speichern: das lange Video aus der Spalte „Verweis“. Dann führt ein
     Link im Short direkt dorthin. Geht auch noch, wenn der Short schon online ist.
  2. **Eigenen Kommentar** einfügen und **anpinnen** (••• → Anpinnen) – geht erst, wenn der Short öffentlich
     ist (ab 17 Uhr). Eine Frage an die Zuschauer, deutsch + 🇬🇧 + 🇧🇷, mit „Abonnieren 🔔“. Claude schreibt den Text,
     schickt ihn mit Link um 17:05 Uhr in den Chat (vorher als geplante Aufgabe anlegen), prüft ihn danach per
     vidIQ und trägt es ein. Ob er angepinnt ist, zeigt vidIQ nicht → Dieter kurz fragen.
- **Recherche 12.12. (vidIQ Max):** Fachbegriffe werden auf YouTube kaum gesucht (< 750/Monat, wenig
  Konkurrenz) → Zuschauer kommen über Shorts-Feed und Empfehlungen, nicht über die Suche. Titel bleiben.
  Shorts-Ideen nach dem, was bei ähnlichen Kanälen läuft („kurz erklärt“, Werkstatt-Irrtum, Mathe-Rätsel,
  3-4-5-Trick). Nur Ideen, die das Programm selbst zeigt (Kehlnaht-Schenkellänge z. B. nicht). Zahlen:
  `Auswertung-SEO.md` („YouTube-Recherche 12.12.“).
- **Titel-Stand 14.12.:** Dieter hat am 12.12. abends die Titel von Y01, Y02, Y04 und Y05 versuchsweise
  geändert (kürzer, ohne „| DT-Profi…“, Suchbegriffe bleiben drin) – **so lassen**: Y01 „Dreieck berechnen
  aus 3 Seiten: Winkel, Fläche & Höhen in Sekunden!“, Y02 „Knotenblech berechnen & DXF-Export: So geht's in
  Sekunden“, Y04 „Gleitsitz H7/g6 oder Pressverband H7/s6? So berechnest du es richtig!“, Y05 (14.12. noch
  einmal) „Rundrohr auf Torsion: Schweißnaht korrekt nach EN 1993-1-8 berechnen“. Y03 hatte er am 14.12.
  in „DT-ProfiSchraube: M16 10.9 Berechnung in der Praxis“ geändert – dabei fiel „VDI 2230“ (wichtigster
  Suchbegriff) weg → nach Absprache von Claude **zurückgestellt** auf den ursprünglichen Titel.
  Regel: Titel möglichst nur einmal ändern und dann 1–2 Wochen messen. **Titeländerungen macht nur
  Claude, nicht Dieter von Hand in der App** (Dieters Wunsch 14.12.) – meist im YouTube-Chat; seit 20.12.
  darf auch der Hauptchat nach Dieters Freigabe direkt ändern (er macht die große Auswertung inkl.
  YouTube), notfalls jeder Chat im Projekt. Wer ändert, trägt es hier ein (vidIQ
  `vidiq_video_change_history` zeigt den Verlauf).
- **S07, Titel seit 29.12.:** „Kehlnaht an der Konsole: Welches a-Maß reicht? #shorts #bautechnik #schweißen“ (Dieters Wunsch:
  alter Titel, nur um zwei Hashtags ergänzt; per vidIQ gesetzt). Vom 28.12. abends bis 29.12. nachts stand dort versehentlich
  „Statik-Quickie: Konsole sicher verschweißen …“ – für die Auswertung ~11.1. ohne Bedeutung (149 Aufrufe vorher und nachher).
- **Tags der Shorts** (16.12.): Dieter hat bei S01–S05 mit vidIQ („Optimieren“) Tags ergänzt (z. B. shorts,
  einfach erklärt, Geometrie/Mathe, mechanik, ingenieur, studium, englische wie mathematics/welding).
  Titel und Beschreibungen unverändert. Tags wirken laut YouTube nur wenig; nur passende Begriffe nehmen
  (nichts, was das Video nicht zeigt).
- **Kanal-Keywords** (14.12., von Dieter in YouTube Studio im Browser gesetzt – ⚙ Einstellungen → Kanal →
  Keywords; in der Studio-App nicht vorhanden): DT-ProfiTools, Maschinenbau, Konstruktion, Werkstatt,
  Technische Berechnung, Berechnungsprogramm, Dreieck berechnen, Knotenblech, Schraubenberechnung, VDI 2230,
  Passung berechnen, ISO 286, Schweißnaht berechnen, EN 1993-1-8, Eurocode 3, Kosinussatz, engineering
  calculator, bolt calculation, weld calculation. Wirkung laut YouTube gering (Titel/Beschreibung/Tags der
  Videos zählen mehr). Studio-Link im Dashboard → Schnellzugriff.
- Upload-Tageslimit: gratis 3/Tag; im Tarif **Max** (seit 12.12.) meldete vidIQ beim 4. Upload am
  selben Tag keine Grenze mehr.

- Y04: Im Rechenweg steht bei Schritt 27/32 „— artok“ – nur ein Anzeigefehler, gerechnet wird
  richtig. Dieter behebt ihn erst beim nächsten Programm-Update (Quellcode, Test- und
  Vollversion); das kann lange dauern. Danach Y04 neu aufnehmen (Webseite und YouTube).
- Alle alten Videos (V1–V8, drei Teaser) sind gelöscht – Verlauf in `Erledigt.md`.

## YouTube-Kanal – Arbeitsweise

- **Alle vidIQ-Werkzeuge mit Kosten und Grenzen:** Projekt-Dokument `claude/vidIQ.md`.
- **Upload über vidIQ: Claude lädt selbst hoch (seit 30.12. abends, getestet mit Video und Bild).** Dieter hat
  `storage.googleapis.com` und `mcp.vidiq.com` freigegeben, er muss keine Dateien mehr auswählen. Kostet keine Credits.
  1. **Video:** `vidiq_video_upload` mit `localFile` (Pfad, genaue Größe in Bytes, `video/mp4`) → den Befehl aus der Antwort
     in der Shell ausführen (gilt 1 Stunde) → `vidiq_video_upload` mit der `uploadId`, bis `ready` → `vidiq_media_file_info`
     (Länge und Größe prüfen).
  2. **Kachel:** `vidiq_upload_image` nur mit `fileName` → Datei mit `curl -X PUT --data-binary @Datei` an die `uploadUrl`
     schicken (gilt 10 Minuten, nur einmal) → `vidiq_upload_image` mit der `transferId` → `imageId`.
  3. **YouTube:** Entwurf mit `vidiq_social_post_draft_create` (Titel, Beschreibung, Schlagwörter, Kategorie, Sichtbarkeit,
     Kachel), Dieter zeigen, **erst nach seiner Freigabe** `vidiq_social_post_publish`.
  - Die Links aus 1 und 2 sind geheime Kurzzeit-Links: nie in eine Datei oder ein Repo schreiben.
  - Playlists und Zielgruppe trägt weiter Dieter ein. Tarif **Max** seit 12.12.2026 (6.000 Credits/Monat, neu am 12.);
    Upload-Tageslimit: siehe oben. Vorschaubild austauschen (`vidiq_update_video_thumbnail`) noch nicht getestet.
- **Ausweichweg A:** vidIQ-Fenster im Chat (`vidiq_file_upload`): Dieter wählt die Dateien einzeln aus, weil das Tablet sie
  umbenennt („Use uploaded in chat“; geht auch am Handy).
- **Ausweichweg B:** Dieter lädt die MP4 in der Studio-App als „Privat“ hoch → kopiert den Link →
  Claude setzt per vidIQ (`vidiq_update_video`) Titel, Beschreibung, Tags und Sichtbarkeit; die
  Kategorie 28 „Wissenschaft & Technik“ stellt Dieter dann in der App ein (vidIQ kann sie nicht).
- **Danach immer prüfen**, ob Titel und Vorschaubild zusammenpassen.
- **Änderungen am Kanal seit 17.12.2026 nur noch über vidIQ** (Titel, Beschreibung, Tags,
  Sichtbarkeit: `vidiq_update_video`; Vorschaubild: `vidiq_update_video_thumbnail`; Antworten auf
  Kommentare: `vidiq_reply_to_comment`) – jeweils nur nach Dieters ausdrücklicher Freigabe.
  **Windsor ist für YouTube nicht mehr verbunden** (Windsor ab 19.12. im Gratis-Tarif, nur
  Pinterest; Stand und Gründe: `Zugaenge.md`).
- **Beschreibungs-Schema:** Aufgabe · Ergebnis · Kapitel · Testversion-Link · Preis Vollversion ·
  „Bildschirmaufnahme des Programms, Schnitt mit KI-Unterstützung.“ · Impressum/Datenschutz.
- **Kapitel:** erster Zeitstempel 0:00, jedes Kapitel ≥ 10 s.
- **Kanal-Links (seit 1.12.):** 1. „Programme kostenlos testen“ → https://dt-profidreieck.de/
  (wird unter dem Kanalnamen angezeigt), 2. Impressum, 3. Datenschutz (`datenschutz.html#youtube`).
- **Vorschaubilder (Kacheln):** große Kacheln (Dieters Motive, Schrift von Claude vergrößert) seit
  1.12. bei allen fünf Videos. YouTube erlaubt ohne „erweiterte Funktionen“ (Ausweis/Video-Selfie,
  bewusst nicht aktiviert) nur wenige eigene Vorschaubilder pro Tag. Die alten Kachel-Dateien
  lagen nur in Claudes Arbeitsumgebung und sind weg; öffentlich abrufbar über
  `https://i.ytimg.com/vi/<Video-ID>/maxresdefault.jpg`. **Neue Kacheln dauerhaft hier im Repo
  ablegen** (`_youtube/kacheln/`). **Seit 16.12. liegen dort alle 5 aktuellen Kacheln** (von Dieter
  am 15.12. mit vidIQ verbessert), die vorherigen in `_youtube/kacheln/urspruenglich/` – Einzelheiten
  `_youtube/kacheln/README.md`.
- **Bilder:** Kanalbild = Webseiten-Logo (800 × 800), Banner 2560 × 1440 (Schrift im sicheren
  Bereich 1546 × 423).
- **Veröffentlichung Y01–Y05:** 1./3./5./7./9.12.2026 je 17 Uhr, Claude schaltet per geplanter
  Aufgabe um (YouTube-Chat).

## Playlists (seit 5.12.2026)

Jede Playlist beginnt mit einem nicht gelisteten 9-s-Intro (Titelbild, weil YouTube keine eigenen
Playlist-Bilder erlaubt). Neue Videos kommen in die Programm-Playlist **und** die Gesamtübersicht –
**seit 17.12.2026 trägt Dieter sie in der YouTube-App ein** (Windsor-YouTube entfernt, vidIQ kann
keine Playlists); Claude nennt ihm dazu Video und Playlists.

| Playlist | ID | Intro | Videos |
|---|---|---|---|
| DT-ProfiTools – Gesamtübersicht | PLW1ZJUBWZ5e4 | 7BqKV_L4XbE | Y01–Y05 |
| DT-ProfiDreieck – Dreieck berechnen mit Rechenweg | PLXY47RaN93hI | WXRh6INhzeQ | Y01, Y02 |
| DT-ProfiSchraube – Schraubenberechnung nach VDI 2230 | PLHjXzJkUqYRQ | ris0B24ffy0 | Y03 |
| DT-ProfiPassung – Passungen nach ISO 286 | PLXkTbNVo_IZQ | 1NaJ-NbbZ90 | Y04 |
| DT-ProfiSchweißnaht – Schweißnaht nach EN 1993-1-8 | PLC8qaC_yXNMM | AUz4i_bysVk | Y05 |
| Eigene Videos (öffentlich, vor privaten Inhalten auf „Privat“) | PLfRJ5abEEqwQ | gywt_Y1QWsI | – |

- Intro-Werkzeug: lag nur in Claudes Arbeitsumgebung und ist weg; bei Bedarf neu bauen
  (Bild 16:9 mit dunklem Rand, langsamer Zoom, Musik, Textzeile mit Thema und
  „Kostenlos testen: dt-profidreieck.de“) und dann hier im Repo ablegen.
- **Achtung App:** „Speichern“ legt ein Video zusätzlich in die zuletzt benutzte Playlist – beim
  Anlegen weiterer Playlists auf „Ändern“ tippen und danach prüfen, wo das Video gelandet ist.

## Entscheidungen (YouTube)

- Claude filmt selbst im Browser, Musik selbst erzeugt, kein eingebettetes YouTube auf den
  eigenen Seiten (25.11.).
- Schraube-Video mit M16 10.9 (Beispiel „Kombiniert“), die Startseite zeigt M12 und M16 (26.11.).
- Y02 mit der Vollversion gefilmt, Werkstück von Claude gewählt (Knotenblech 400/250/70°) (27.11.).
- Kanal „DT-ProfiTools“ als Brand-Konto, Kanalbild A + Banner 3, Datenschutz-/Impressum-Links;
  Videos erst privat, dann alle zwei Tage eins öffentlich um 17 Uhr (29./30.11.).
- Playlists: je Programm eine, dazu Gesamtübersicht und „Eigene Videos“; Titelbild über ein nicht
  gelistetes 9-s-Intro an erster Stelle (4./5.12.).

## Werkzeuge (`werkzeuge/`)

Skripte, mit denen die Videos entstanden sind (Python + Playwright + ffmpeg, laufen in Claudes
Umgebung). Für ein neues Video kopieren und anpassen.

| Datei | Aufgabe |
|---|---|
| `capture.py` | Programm öffnen, Werte über den Assistenten eingeben, Bildschirmfotos (2×), Rechenweg und Zeichnung |
| `tiles.py` | Lage der Ergebnis-Kacheln für die Hervorhebungen |
| `cards.py` | Vorspann, Aufgaben-Karte, Abspann als Ebenen (HTML → PNG) |
| `render.py` | Szenen zusammensetzen (Kamera, Bildunterschriften, Übergänge) → je Szene eine MP4 |
| `audio.py` | Hintergrundmusik und Geräusche erzeugen |

- Y05: `werkzeuge/y05/` (Beispiel laden, Bereiche aufklappen, Ergebnis, Nahtbild, „Rechenweg im Detail“ mit 7 Stationen).
- Y03: `werkzeuge/y03/` (Beispiel laden, Bereiche, Ergebnis kurz, Visualisierung mit Kamerafahrt, Rechenweg mit 8 Stationen).
- Y04: `werkzeuge/y04/` (zwei Teile, Kamerafahrten innerhalb eines Bildes, Rechenweg mit hohem Browserfenster aufnehmen).
- Y02: `werkzeuge/y02/` (Vollversion lokal, Assistent, Zeichnung ohne Hilfslinien, DXF-Export; `cad.py` zeichnet die DXF-Vorschau aus der heruntergeladenen Datei mit ezdxf, `vtt.py` erzeugt die Untertitel aus den Szenen).
- Zusammenfügen: `ffmpeg -f concat -safe 0 -i list.txt -c copy` und Ton mit `loudnorm=I=-16:TP=-1.5`.
- **Shorts** (S01–S04, seit 12.12.): `werkzeuge/shorts/` mit eigener [README](werkzeuge/shorts/README.md)
  (Handy-Format 1080 × 1920, fast ohne Text, Titelbild = erstes Bild, keine eigenen Kachelbilder).

## Ordner-Inhalt

- `README.md` – diese Übersicht (Regeln, Ablauf, Dateien, Kanal-Arbeitsweise, Playlists, Werkzeuge)
- `videoliste.md` – Inhalt, Ziel-Suchbegriffe und Ziel-Seite je Video
- `werkzeuge/` – Skripte zum Filmen, Schneiden und für den Ton
- `kacheln/` – neue Vorschaubilder (bei Bedarf anlegen)
- später je Video eine Datei `Y01-….md` mit Drehbuch, Titeln und Beschreibungen DE/EN/PT
