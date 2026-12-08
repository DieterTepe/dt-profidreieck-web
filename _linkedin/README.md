# LinkedIn – Arbeitsordner

Stand: 08.12.2026 (angelegt) · Besitzer: Dieter Tepe

**Dies ist die einzige Stelle für die ausführlichen LinkedIn-Regeln und die Beitragsliste.**
`Projekt.md` im Claude-Projekt „Überarbeiten“ enthält nur eine Kurzfassung und verweist hierher.
Zahlen (Impressionen, Reaktionen, Klicks) stehen später in `Auswertung-SEO.md`, der Verlauf in `Erledigt.md`.

Der Ordner wird von GitHub Pages nicht veröffentlicht (Name beginnt mit `_`).

## Profil und Weg

- **Profil:** https://www.linkedin.com/in/dieter-tepe-702117430 (persönliches Profil, Dieter postet als er selbst)
- **Weg:** Typefully (Gratis-Tarif), Social-Set-ID **377344**, Konto „dietertepe702117430“.
  10 veröffentlichte Beiträge pro Monat, neu am 1. jedes Monats.
- **Geprüft 8.12.:** Entwurf über die Schnittstelle anlegen geht im Gratis-Tarif (Test-Entwurf
  angelegt und gleich wieder gelöscht). Bilder: `create_media_upload` (PUT der Datei ohne
  Zusatz-Header), dann `media_ids` im Entwurf.
- Windsor bedient nur Unternehmensseiten, nicht das persönliche Profil – für LinkedIn nicht nutzen.

## Regeln

- **Claude legt nur Entwürfe an.** Veröffentlichen oder Planen (`publish_at`) erst nach Dieters
  ausdrücklicher Freigabe je Beitrag. Kein automatisches Posten (Entscheidung 3.12. in `Projekt.md`).
- **Nur echte Rechenbeispiele** aus den Programmen bzw. von den Startseiten/Videos (Zahlen wie in
  `_pinterest/pins.json` und `_youtube/videoliste.md`). Keine erfundenen Zahlen, keine KI-Fantasie-Formeln.
- **Ein Link je Beitrag:** passendes YouTube-Video oder passende Startseite (DE/EN/PT je nach
  Sprache), **ohne Tracking-Zusätze** (kein `?si=`, kein `utm_`).
- **Bilder:** vorhandene Pin-Bilder (`Landigpage_Daten/pins/`, 1000 × 1500) oder echte
  Programmbilder. Canva nur nach Freigabe.
- **Sprache:** Deutsch zuerst. Englisch / Portugiesisch (Brasilien) nur, wenn Dieter es sagt.
- **Ton:** sachlich, Werkstatt/Konstruktion. Offen sagen, dass es Dieters eigenes Programm ist.
  Wenige Hashtags (3–4), keine Übertreibungen, keine Emojis-Flut.
- Begriffe nach der Begriffs-Tabelle in `Auswertung-SEO.md` (A4).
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

Status: Vorschlag · Text im Chat · Entwurf (Typefully) · geplant · veröffentlicht

| Nr. | Thema | Zahlen (echt) | Link | Bild | Sprache | Datum (Vorschlag) | Status | LinkedIn-Link |
|---|---|---|---|---|---|---|---|---|
| L01 | Schweißnaht am Rohr unter Torsion | Rundrohr 114,3 × 6, Kehlnaht a = 4 mm, S235, T = 9 kNm → τ∥ = 113,3 N/mm², σ_v = 196,3 ≤ 360 N/mm², η = 0,55 | https://youtu.be/m0NBcqhuKdc (Y05) | `pin-schweissnaht-video.jpg` | DE | Do 10.12.2026 | Vorschlag | – |
| L02 | Passung H7/g6 und Pressverband H7/s6 | 25 H7/g6: Spiel 7 … 41 µm · 60 H7/s6: Übermaß 23 … 72 µm, Fugendruck 24,3 … 88,6 N/mm², 962 N·m, Einpresskraft 116,9 kN, Nabe 211 °C | https://youtu.be/S7Y-1CLh-X4 (Y04) | `pin-passung-video.jpg` | DE | Di 15.12.2026 | Vorschlag | – |
| L03 | Schraube M16 10.9 nach VDI 2230 | Klemmlänge 40 mm, 12 kN axial, 4 kN quer → F_Mzul = 106.119 N, M_A = 274 N·m, S_F 1,25 · S_P 1,38 · S_G 1,30 | https://youtu.be/c_hOLzBPb5M (Y03) | `pin-schraube-video.jpg` | DE | Do 17.12.2026 | Vorschlag | – |
| L04 | Knotenblech als DXF an die CNC | a = 400 mm, b = 250 mm, γ = 70° → c = 392,55 mm, α = 73,24°, β = 36,76°, A = 46.984,63 mm² | https://youtu.be/oaaQ4LodDWI (Y02) | `pin-dreieck-video.jpg` | DE | Do 7.1.2027 | Vorschlag | – |
| L05 | Dreieck aus 3 Seiten: Fläche, Winkel, Höhe | a = 7, b = 5, c = 6 mm → α = 78,46°, β = 44,42°, γ = 57,12°, A = 14,70 mm² (Höhen vor dem Schreiben im Programm ablesen) | https://youtu.be/-lu2qksggNk (Y01) | `pin-dreieck-de.jpg` | DE | Di 12.1.2027 | Vorschlag | – |

Abstand: etwa ein Beitrag alle 5–7 Tage, Di/Do morgens (ca. 8 Uhr deutscher Zeit); Pause
über Weihnachten/Neujahr. Plan noch nicht freigegeben (8.12.).

## Entscheidungen (LinkedIn)

- **8.12.:** Weg über Typefully bestätigt (Entwurf per Schnittstelle geht im Gratis-Tarif).
  Regeln und Beitragsliste hier im Repo. Plan (Themen, Reihenfolge, Abstand) als Vorschlag an Dieter.
