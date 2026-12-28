# Leitfaden: das tägliche Reel für @pipnpips

Jeden Tag um 19:00 Uhr (Europe/Berlin) geht genau ein Reel mit der nächsten Lektion online. Keine Karussells mehr, keine Bilderposts. Dieser Leitfaden beschreibt, wie ein Reel entsteht. Die Folgen 26 bis 30 in `folgen/` sind fertige Muster: **vor dem Schreiben immer zwei davon ganz lesen** (30 und 28 oder 27).

## 1. Ablauf

```
cd tools/reels
bash setup.sh                                # einmal pro Umgebung, ca. 2 Minuten, endet mit BEREIT
python3 lektion.py <n>                       # Inhalt der Lektion n-1, n, n+1
python3 kurse.py XAUUSD "2021-10-13 00:00" "2021-10-13 21:45" text    # echtes Beispiel suchen
# folgen/<n>/ anlegen: skript.py, gruppen.js, szenen.js, daten.json, post.json
python3 audio.py <n> 2>&1 | grep -E "^SATZ|^DAUER|^ZEIT|^ANKER|Error"    # ca. 2 bis 4 Minuten
python3 film.py <n> check /tmp/k             # 2 Kontrollbögen (/tmp/k_1.png, _2.png) + Textprüfung
bash render.sh <n> ../../reels/lektion-<n>.mp4                          # ca. 3 bis 5 Minuten, Timeout 600 s setzen
python3 tonpruefung.py <n> ../../reels/lektion-<n>.mp4 2>&1 | grep -E "^OK|UNDEUT|TONPR"
```

`audio.py` behält fertige Sätze. Nur geänderte Sätze werden neu gesprochen.

## 2. Aufbau, immer gleich

1. **hook** (0 bis 5 s): spricht den Zuschauer mit „du" an, macht neugierig, dazu ein kurzer Wortwechsel mit Pip.
2. **Problem**: was viele falsch machen (steht im Feld `haeufigster_fehler` der Lektion).
3. **Folge mit Beispiel**: Pip macht den Fehler, möglichst an einem echten Chart, mit Betrag.
4. **Lösung mit Beispiel**: so geht es richtig, am selben Beispiel.
5. **Vorteil**: beginnt mit „Dein Vorteil:". Danach ein ehrlicher Satz zu Grenzen oder Risiko.
6. **cta**: „Folg mir für Lektion X. Und …" Der letzte Halbsatz führt nahtlos in den ersten Satz des Hooks zurück (Schleife). Die Schleife laut lesen: letzter Satz + erster Satz muss Sinn ergeben.

Länge 38 bis 50 Sekunden, 13 bis 16 Sätze, davon 3 bis 5 von Pip.

**Sprache:** ganz einfach, kurze Sätze, wie für einen Freund ohne Vorwissen. Höchstens ein Fachwort pro Satz, sofort erklärt. Keine Gedankenstriche. Keine Werbesprache.
**Pip:** eine sprechende goldene Kerze, naiv, übermütig, liebenswert. Er macht die Fehler, sagt kurze trockene Sätze (3 bis 7 Wörter) und wird nie ausgelacht.
**Hook-Muster:** „Du verlierst nicht wegen des Charts, sondern wegen der Uhrzeit." / „Mit einem Klick kannst du 100.000 Euro bewegen." Jede Folge ein anderes Muster.

## 3. Feste Regeln

- Keine Signale, keine Kauf- oder Verkaufsempfehlung, keine Gewinnversprechen, keine Prognosen.
- Jede Zahl stimmt: Beträge aus `daten.json` nachrechnen (Gold: 1 Lot = 100 Unzen, EURUSD: 1 Lot = 100.000 Einheiten). Fakten über Regeln, Behörden, Steuern, Sessions vorher im Netz bei einer verlässlichen Quelle prüfen.
- Echte Beispiele mit Datum in der Überschrift und im Text als „nachträglich ausgesucht" kennzeichnen. Kurse gibt es bis 04.03.2022. Erfundene Beispiele heißen „Beispiel".
- „Charts by TradingView (Lightweight Charts)" bleibt in jedem Chart sichtbar.
- Unten im Bild steht nur „Keine Anlageberatung". Kein KI-Hinweis im Bild.
- In der Beschreibung bleibt „Stimmen mit KI erstellt" und beim Planen `isAiGenerated: true` (Lizenz der Stimmen).
- Stimmen nicht ändern (`kern.py`): Kommentator und Pips Stimme sind vom Nutzer ausgesucht.
- Niemals den Gold Pit Hub oder andere Kurse, Personen oder Marken nennen. Broker nicht empfehlen oder schlechtmachen.
- Keine fremde Musik. Musik und Geräusche macht `audio.py` selbst.

## 4. skript.py

`E=dict(turn=…, quiet=[…], lines=[…], sfx=[…], cues=dict(…))`

- `lines`: `(szene, 'n'|'p', kürzel, gesprochen, gezeigt oder None, pause danach)`. **Zahlen im gesprochenen Text ausschreiben** („zwölfhundert"), im gezeigten Text als Ziffern („1.200"). Szenen heißen frei, aber die erste ist `hook`, die letzte `cta`. Letzter Satz endet mit Doppelpunkt oder Komma.
- Anker: `'h1'` Satzanfang, `'h1$'` Satzende, `'h1:Wort'` Beginn des Wortes (so geschrieben wie im gesprochenen Text), dazu `+.2` oder `-.1`.
- `turn`: Kürzel des ersten Satzes der Lösung (Musik wird dort heller). `quiet`: Bereiche ohne Musik, immer für den Dialog im Hook.
- `sfx`: `(anker, name[, lautstärke oder dauer])`: click pop yawnpop ding ding2 tick2 boom whoosh chime coin fall (bei fall ist der dritte Wert die Dauer). Ein whoosh etwa .25 vor jedem Szenenwechsel.
- `cues`: Zeitpunkte für das Bild, in `szenen.js` als `C.name`.
- Schlecht verständliche Pointen umformulieren (kurze Einsilber wie „Ups" meiden, Fremdwörter meiden).

## 5. gruppen.js, daten.json, szenen.js

`const EPG=[['hook','lot'],['kauf','sturz'],['groessen','vergleich'],['vorteil','cta']];` vier Gruppen für den Fortschrittsbalken, jede Szene genau einmal.
`daten.json`: `{"GOLD": [Kerzen]}` aus `kurse.kerzen(…)`, in `szenen.js` als `DATA.GOLD`. Ohne Chart weglassen.
`szenen.js`: `const EP={label:'CHART-FÜHRERSCHEIN · LEKTION 30',loop:C.dran,draw:{szene(t,u,e){…}}};` mit t = Zeit im Video, u = Zeit in der Szene, e = Startzeit für Einblendungen. `EP.loop` = Beginn des letzten Halbsatzes, ab da wird der Hook bei t=0 gezeichnet. Darum muss der Hook **bei t=0 schon vollständig zu sehen** sein (Kopfzeile mit Start -1).

Bildplatz 1080 × 1920: Titelzeile und Balken macht `main.js` (y 226 bis 260). Überschrift `head` y um 330 bis 400. Inhalt y 440 bis 1100. Untertitel y 1118 bis 1222, **dort nichts anderes hinlegen**. Pip bei `(W/2,1424)` Größe 1. Hinweis y 1657. Seitlich 60 Pixel Rand.

Bausteine aus `lib.js`:
- Hintergrund: `x.drawImage(BG.gold|red|green|blue,0,0); floor(t); dust(t)`; Grün mit `floor(t,'#12231a','#182e22'); dust(t,'#8fe0c0')`. Gold = neutral, Rot = Fehler, Grün = Lösung, Blau = Nacht.
- Kopf: `head(text,start,t,['betonte','wörter'],farbe,größe)`, höchstens 2 Zeilen, größe 66 bis 88. Betonte Wörter klein und ohne Satzzeichen.
- Chart: `const c=setChart(A,n,span)` zeigt n Kerzen (auch gebrochen, dann wächst die letzte), `panel(c,e,t,()=>{…Markierungen…})`, `pt(i,preis)` → {X,Y}, `mark(pt(i,p),'Text',farbe,k)`, `pl(preis,farbe,'Titel')`, `clearL()` am Anfang jeder Chart-Szene, `idx(A,'2021-10-13T14:30:00')`. Oben in der Datei: `SYM`, `SUB`, `DEC` setzen (Gold 2, Euro 4 Stellen und `ser.applyOptions`, siehe Folge 30). Im Chart liegt unten der Untertitel über den letzten 40 Pixeln.
- Figur: `pip(X,Y,größe,laune,t,{pop:e,look:[x,y],arms:[links,rechts],sweat:true,tilt,jump,run})`, Launen: happy excited shock sad think confident sleep.
- Text und Flächen: `tx(text,x,y,größe,farbe,'center',gewicht)`, `card(x,y,b,h,farbe,radius,rand)`, `pill(text,x,y,hintergrund,schrift,größe)`, `bubble(text,x,y,k,t,farbe)`, `big(text,x,y,größe,farbe,k)`, `at(x,y,k,()=>{…um 0,0…})` lässt etwas aufploppen, `money(x,y,betrag,k,farbe)`.
- Dinge: `button(x,y,s,druck,t,text)`, `coinD(x,y,r,drehung)`, `candles(n,versatz,y,steigung,deckkraft,t)`, `clock(x,y,r,stunde,rot)`, `stars(t)`, `moon`, `sun`, `zzz`, `basket`, `palm`, `bus`, `mini`. Neues gern selbst zeichnen (wie `kiste` in Folge 30).
- Wirkung: `cam(zoom,cx,cy,wackeln,t)` immer in `x.save()/x.restore()` und **nie um Pip**, `hit(t,zeitpunkt,stärke)`, `vign(stärke)`; Verläufe `ease io back clamp`.
- Schluss: `cta(t,u,e){endScene(t,e,<nächste Lektion>,'<Neugier-Satz zur nächsten Lektion>',C.<loop>)}`.
- Farben: `UP DN G GL IV MU`.

Jede Szene braucht Bewegung im Takt der Wörter (Cues), alle 2 bis 4 Sekunden etwas Neues, große Zahlen, ein klares Motiv statt vieler kleiner.

## 6. Prüfen, bevor etwas geplant wird

Ein Reel darf nur raus, wenn alles erfüllt ist:
- [ ] `film.py check`: `FEHLER []`, kein „TEXT RAND", kein „TEXT UNTER UNTERTITEL" bei wichtigen Texten.
- [ ] Beide Bögen **wirklich angesehen**: nichts ragt heraus, nichts verdeckt Pip, Überschrift passt zum Satz, Bild bei 0.0 s vollständig, letztes Bild gleich erstem.
- [ ] `tonpruefung.py`: 0 undeutlich. Bei PRUEFEN den gehörten Text lesen: nur andere Schreibweise ist in Ordnung (1200 statt zwölfhundert), sonst Satz umformulieren.
- [ ] Zahlen in Ton, Bild und Beschreibung sind gleich und nachgerechnet.
- [ ] Video 1080 × 1920, h264 und aac, 35 bis 60 s, unter 30 MB.

## 7. Beschreibung (post.json, Feld `text`)

Erste Zeile: Thema in Suchworten. Dann 2 bis 3 kurze Absätze oder eine Liste mit „›", eine Frage für die Kommentare, dann „Lektion X vom Chart-Führerschein. …Hinweis zum Beispiel… Stimmen mit KI erstellt." und „18+ | Keine Anlageberatung. Trading birgt hohe Verlustrisiken." Zuletzt höchstens 5 Hashtags, darunter #chartführerschein. Unter 1.500 Zeichen.

## 8. Hochladen und planen

1. Commit (Name PipNPips, E-Mail noreply@pipnpips.local) und Push auf main. Danach muss `https://raw.githubusercontent.com/mudassar97/instagram/main/reels/lektion-<n>.mp4` mit 200 antworten. Geänderte Videos bekommen einen neuen Dateinamen (`-v2`), alte Adressen sind zwischengespeichert.
2. Buffer (Organisation und Kanal stehen in `state.json`): `upload_asset` mit der Adresse, bei „processing" mit `list_assets` warten bis „ready". Dann `create_post`: `schedulingType automatic`, `mode customScheduled`, `dueAt` 19:00 Uhr Berlin (Winter +01:00, Sommer +02:00), `assets [{"video":{"id":…,"metadata":{"thumbnailOffset":300}}}]`, `metadata {"instagram":{"type":"reel","shouldShareToFeed":true,"isAiGenerated":true}}`.
3. Ist in Buffer auch ein TikTok-Kanal verbunden, dasselbe Video zur selben Zeit dort planen, mit `metadata {"tiktok":{"isAiGenerated":true}}`.
4. `state.json` unter `reels` nachführen (nächste Lektion, Verlauf mit Lektion, Datum, Video, buffer_id), Commit und Push.
