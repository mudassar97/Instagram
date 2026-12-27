# Pip-Reels

Aufbau: Hook > Problem > Auswirkung mit Beispiel > Lösung mit Beispiel > Vorteil > Schluss.

1. `script.json`: Text je Szene. `audio.py`: Erzähler (Supertonic 3 über sherpa-onnx, Stimme 5, Tempo 1.22), Pips Sätze aus der Aufnahme des Inhabers (nicht im Repo), eigene Musik.
2. `page.html` + `film.py`: Animation Bild für Bild, Chart mit TradingView Lightweight Charts 5.4 (npm, Apache 2.0). Der Hinweis "Charts by TradingView" muss sichtbar bleiben.
3. `gold.json`: XAUUSD M15 aus ejtraderLabs/historical-data (Apache 2.0, bis 04.03.2022).
4. ffmpeg: H.264, AAC 48 kHz, -14 LUFS. Danach Ton mit Whisper gegenprüfen.

Pfade zeigen auf /home/claude/... und müssen in einer neuen Umgebung angepasst werden.
