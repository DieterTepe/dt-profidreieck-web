# LinkedIn – Arbeitsordner

Stand: 1.1.2027 (L01–L03 erschienen; L04 geplant 7.1., L05 geplant 12.1., je 8 Uhr DE) · Besitzer: Dieter Tepe

**Dies ist die einzige Stelle für die ausführlichen LinkedIn-Regeln und die Beitragsliste.**
`Projekt.md` im Claude-Projekt „Überarbeiten“ enthält nur eine Kurzfassung und verweist hierher.
Zahlen (Impressionen, Reaktionen, Klicks) stehen in `Auswertung-SEO-2.md`, der Verlauf in der
aktuellen Verlaufsdatei (Name: Tabelle in `Projekt.md`).

Der Ordner wird von GitHub Pages nicht veröffentlicht (Name beginnt mit `_`).

## Profil und Weg

- **Profil:** https://www.linkedin.com/in/dieter-tepe-702117430 (persönliches Profil, Dieter postet als er selbst)
- **Weg:** Typefully (Gratis-Tarif), Social-Set-ID **377344**, Konto „dietertepe702117430“.
  10 veröffentlichte Beiträge pro Monat, neu am 1. jedes Monats.
- **Bild-Upload:** Die Domain `typefully-user-uploads.s3.amazonaws.com` hat Dieter am 12.12. in claude.ai freigegeben (Einstellungen → Funktionen → Erlaubte Websites); seitdem lädt Claude die Bilder selbst hoch (vorher Fehler 403).
- **Geprüft 8.12.:** Entwurf über die Schnittstelle anlegen geht im Gratis-Tarif (Test-Entwurf
  angelegt und gleich wieder gelöscht). Bilder: `create_media_upload` (PUT der Datei ohne
  Zusatz-Header), dann `media_ids` im Entwurf.
- Windsor bedient nur Unternehmensseiten, nicht das persönliche Profil – für LinkedIn nicht nutzen.

## Regeln

- **Claude legt nur Entwürfe an.** Veröffentlichen oder Planen (`publish_at`) erst nach Dieters
  ausdrücklicher Freigabe je Beitrag. Kein automatisches Posten (Entscheidung 3.12. in `Entscheidungen.md`).
- **Nur echte Rechenbeispiele** aus den Programmen bzw. von den Startseiten/Videos (Zahlen wie in
  `_pinterest/pins.json` und `_youtube/videoliste.md`). Keine erfundenen Zahlen, keine KI-Fantasie-Formeln.
- **Link in den ersten Kommentar** (Typefully `settings.first_comment`), im Text nur „Video mit Rechenweg: Link im ersten Kommentar.“ (LinkedIn zeigt Beiträge mit Link im Text seltener).
- **Ein Link je Beitrag:** passendes YouTube-Video oder passende Startseite (DE/EN/PT je nach
  Sprache), **ohne Tracking-Zusätze** (kein `?si=`, kein `utm_`).
- **Bilder:** vorhandene Pin-Bilder (`Landigpage_Daten/pins/`, 1000 × 1500) oder echte
  Programmbilder. Canva nur nach Freigabe.
- **Sprache:** Deutsch zuerst. Englisch / Portugiesisch (Brasilien) nur, wenn Dieter es sagt.
- **Ton:** sachlich, Werkstatt/Konstruktion. Offen sagen, dass es Dieters eigenes Programm ist.
  Wenige Hashtags (3–4), keine Übertreibungen, keine Emojis-Flut.
- Begriffe nach der Begriffs-Tabelle in `Auswertung-SEO-2.md` (A4).
- Ändern sich Programmbeispiele, betroffene Beiträge (Entwürfe) prüfen.

## Ablauf je Beitrag

| Schritt | Was | Wer |
|---|---|---|
| 1 | Text und Bild im Chat zeigen | Claude |
| 2 | Änderungen, „freigegeben“ | Dieter |
| 3 | Entwurf in Typefully anlegen (Bild hochladen), Link zum Entwurf schicken | Claude |
| 4 | „veröffentlichen“ oder „planen für …“ | Dieter |
| 5 | Status, Datum und LinkedIn-Link hier in die Liste | Claude |

## Beitragsliste

Status: Vorschlag · freigegeben (Plan) · Text im Chat · Entwurf (Typefully) · geplant · veröffentlicht

| Nr. | Thema | Zahlen (echt) | Link (erster Kommentar) | Bild | Sprache | Datum | Status | LinkedIn-Link |
|---|---|---|---|---|---|---|---|---|
| L01 | Schweißnaht am Rohr unter Torsion | Rundrohr 114,3 × 6, Kehlnaht a = 4 mm, S235, T = 9 kNm → τ∥ = 113,3 N/mm², σ_v = 196,3 ≤ 360 N/mm², η = 0,55 | https://youtu.be/m0NBcqhuKdc (Y05) | `pin-schweissnaht-video.jpg` | DE | Di 15.12.2026, 8:01 Uhr DE | **veröffentlicht** (Typefully 12610345; 15.12., 9:30 Uhr DE: 1 Like) | https://www.linkedin.com/feed/update/urn:li:share:7538498350950682626 |
| L02 | Passung H7/g6 und Pressverband H7/s6 | 25 H7/g6: Spiel 7 … 41 µm · 60 H7/s6: Übermaß 23 … 72 µm, Fugendruck 24,3 … 88,6 N/mm², 962 N·m, Einpresskraft 116,9 kN, Nabe 211 °C | https://youtu.be/S7Y-1CLh-X4 (Y04) | `pin-passung-video.jpg` | DE | Do 17.12.2026, 8:01 Uhr DE | **veröffentlicht** (Typefully 12614753; Dieter: „sieht sehr gut aus“) | https://www.linkedin.com/feed/update/urn:li:share:7539223128162369537 |
| L03 | Schraube M16 10.9 nach VDI 2230 | Klemmlänge 40 mm, 12 kN axial, 4 kN quer → F_Mzul = 106.119 N, M_A = 274 N·m, S_F 1,25 · S_P 1,38 · S_G 1,30 | https://youtu.be/c_hOLzBPb5M (Y03) | `pin-schraube-video.jpg` | DE | Fr 1.1.2027, 10:27 Uhr DE (vorgezogen, Dieters Wunsch) | **veröffentlicht** (Typefully 13154124) | https://www.linkedin.com/feed/update/urn:li:share:7544695805257965569 |
| L04 | Knotenblech als DXF an die CNC | a = 400 mm, b = 250 mm, γ = 70° → c = 392,55 mm, α = 73,24°, β = 36,76°, A = 46.984,63 mm² | https://youtu.be/oaaQ4LodDWI (Y02) | `pin-dreieck-video.jpg` | DE | Do 7.1.2027, 8 Uhr DE | **geplant** (Typefully 13154125) | – |
| L05 | Dreieck aus 3 Seiten: Fläche, Winkel, Höhe | a = 7, b = 5, c = 6 mm → α = 78,46°, β = 44,42°, γ = 57,12°, A = 14,70 mm² → h_a = 4,20, h_b = 5,88, h_c = 4,90 mm | https://youtu.be/-lu2qksggNk (Y01) | `pin-dreieck-de.jpg` | DE | Di 12.1.2027, 8 Uhr DE | **geplant** (Typefully 13154127) | – |

Abstand: etwa ein Beitrag alle 5–7 Tage, Di/Do morgens (ca. 8 Uhr deutscher Zeit); Pause
über Weihnachten/Neujahr. Plan am 8.12. freigegeben; Daten um 5 Tage verschoben, weil es erst ab Sa 12.12. weitergeht.

## Entscheidungen (LinkedIn)

- **8.12.:** Weg über Typefully bestätigt (Entwurf per Schnittstelle geht im Gratis-Tarif).
  Regeln und Beitragsliste hier im Repo. Plan (Themen, Reihenfolge, Abstand) als Vorschlag an Dieter.
- **8.12. mittags:** Plan von Dieter freigegeben (Themen, Reihenfolge, Abstand, Deutsch). Link kommt in den
  ersten Kommentar (Claudes Wahl, von Dieter überlassen). Weiter ab Sa 12.12. → neue Daten: L01 15.12., L02 17.12.,
  L03 7.1., L04 12.1., L05 14.1.
- **1.1.2027:** Texte L03–L05 von Dieter abgenommen; L03 auf seinen Wunsch sofort veröffentlicht, L04 und L05 rücken auf 7.1. und 12.1.
