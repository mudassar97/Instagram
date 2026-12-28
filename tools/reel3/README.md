# Reel-Baukasten (Chart-Führerschein mit Pip)

Aufbau jeder Folge: Hook > Problem > Auswirkung mit Beispiel > Lösung mit Beispiel > Vorteil > Schluss, der in den Anfang läuft.

- `scripts.py`: Drehbücher (Text, Pausen, Geräusche, Bildanker). `audio.py <folge>`: Erzähler = Supertonic-Sprecher 5 (Tempo 1.22), Pip = Stimme 3 aus der Auswahl vom 28.12.2026 (`pipvoice.py`, Kennung c04). Jede Zeile wird mit Whisper geprüft.
- `ep/<folge>.js` + `ep/<folge>g.js`: Szenen. `lib.js`, `main.js`, `pip2.js`, `page.html`: gemeinsame Bausteine. `film.py`, `render.sh`: Bilder und Video. `check.py`: Tonprüfung am fertigen Video.
- `data.json`: Kurse aus ejtraderLabs/historical-data (Apache 2.0, bis 04.03.2022), Zeiten in deutscher Zeit.
- "Charts by TradingView" muss im Bild bleiben. Der KI-Hinweis steht im Posttext ("Stimmen mit KI erstellt") und als KI-Kennzeichnung der Plattform; beides nicht weglassen (Lizenz der Stimmen). Im Bild unten steht nur "Keine Anlageberatung".
- Texte für die Posts: `reels/captions.json`.

Pfade zeigen auf /home/claude/reel3 und müssen in einer neuen Umgebung angepasst werden.
