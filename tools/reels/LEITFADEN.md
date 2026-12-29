# Leitfaden: zwei Reels am Tag für @pipnpips

Jeden Tag gehen zwei Reels online (Europe/Berlin). Keine Karussells, keine Bilderposts.

| Zeit | Reihe | Aufgabe | Ordner | Datei |
|---|---|---|---|---|
| 12:00 | **Pips Börsenkrimi** (`krimi`): eine wahre Geschichte von der Börse | Reichweite, Teilen, neue Leute | `folgen/k03` | `reels/krimi-03.mp4` |
| 19:00 | **Chart-Führerschein** (`lektion`): eine Lektion | Folgen, Speichern | `folgen/33` | `reels/lektion-33.mp4` |

Dieser Leitfaden beschreibt, wie ein Reel entsteht. **Vor dem Schreiben immer die zwei letzten Folgen derselben Reihe ganz lesen** (Krimi: k01, k02; Lektion: 30 bis 32). Zeiten und Reihen stehen in `state.json` unter `reels.plaetze` und können sich durch Tests ändern. Was zuletzt gelernt wurde, steht unter `reels.lernen` und **geht diesem Leitfaden vor**, solange es keine feste Regel aus Abschnitt 3 bricht.

## Was ein Reel leisten muss (Recherche 29.12.2026)

- **Die ersten 3 Sekunden:** erster Satz höchstens 3 Sekunden, konkrete Zahl, Widerspruch oder Szene. Bild bei 0.0 s vollständig und in Bewegung. Im Schnitt springen bei Konten dieser Größe rund zwei Drittel in dieser Zeit ab. Kein „Heute geht es um", keine Begrüßung, keine Lektionsnummer als Einstieg.
- **Vor Sekunde 10 eine Wendung,** denn bis dahin schauen die Leute heute im Schnitt. Eine offene Frage bleibt stehen, bis sie später beantwortet wird. Jede offene Frage wird im selben Reel aufgelöst.
- **Alle 2 bis 4 Sekunden ein neues Bild** oder ein sichtbarer Einschlag (Zahl, Stempel, Kameraruck).
- **Ein Merkbild** zwischen Sekunde 25 und 40: höchstens 3 kurze Zeilen, die man speichern will (`merkbild(...)`). Muss ohne Ton verständlich sein.
- **Ein Grund zum Weiterschicken:** eine Geschichte oder Zahl, die man einem Freund erzählen will.
- **Ausblick mit konkreter Frage** statt nur „Folg mir": „Morgen, Fall 3: Ein Mann zerstört eine Bank." Immer das echte nächste Thema.
- **Schleife:** letzter Halbsatz + erster Satz ergeben einen Sinn. Die Schleife ist die Zugabe, nicht der Zweck: Leute folgen für das nächste Mal.
- **Kein Kommentar-Köder** wie „Kommentiere JA" (Instagram empfiehlt das nicht). Offene Fragen sind erlaubt.
- **Fesseln durch Neugier, Witz und Überraschung.** Nie durch Angst, Zeitdruck, Gewinnfantasien oder falsche Versprechen.
- **Hook-Typ abwechseln** und in `state.json` eintragen: `zahl`, `frage`, `behauptung`, `szene`. Nicht zweimal hintereinander derselbe Typ in einer Reihe.

## 1. Ablauf

```
cd tools/reels
bash setup.sh                                # einmal pro Umgebung, ca. 2 Minuten, endet mit BEREIT
python3 lektion.py <n>                       # Inhalt der Lektion n-1, n, n+1 (für Krimis stattdessen faelle.json)
python3 kurse.py XAUUSD "2021-10-13 00:00" "2021-10-13 21:45" text    # echtes Beispiel suchen
# folgen/<n>/ anlegen: skript.py, gruppen.js, szenen.js, daten.json, post.json
python3 audio.py <n> 2>&1 | grep -E "^SATZ|^DAUER|^ZEIT|^ANKER|Error"    # ca. 2 bis 4 Minuten
python3 film.py <n> check /tmp/k             # 2 Kontrollbögen (/tmp/k_1.png, _2.png) + Textprüfung
bash render.sh <n> ../../reels/lektion-<n>.mp4                          # ca. 3 bis 5 Minuten, Timeout 600 s setzen
python3 tonpruefung.py <n> ../../reels/lektion-<n>.mp4 2>&1 | grep -E "^OK|UNDEUT|TONPR"
```

Bei Krimis ist `<n>` der Ordnername, zum Beispiel `k03`, und das Ziel `../../reels/krimi-03.mp4`.

`audio.py` behält fertige Sätze. Nur geänderte Sätze werden neu gesprochen.

## 2. Aufbau

### Chart-Führerschein, immer gleich

1. **hook** (erster Satz höchstens 3 s, mit Wortwechsel höchstens 5 s): spricht den Zuschauer mit „du" an, macht neugierig, dazu ein kurzer Wortwechsel mit Pip.
2. **Problem**: was viele falsch machen (steht im Feld `haeufigster_fehler` der Lektion).
3. **Folge mit Beispiel**: Pip macht den Fehler, möglichst an einem echten Chart, mit Betrag.
4. **Lösung mit Beispiel**: so geht es richtig, am selben Beispiel.
5. **Vorteil**: beginnt mit „Dein Vorteil:". Danach ein ehrlicher Satz zu Grenzen oder Risiko.
6. **cta**: „Folg mir für Lektion X. Und …" Der letzte Halbsatz führt nahtlos in den ersten Satz des Hooks zurück (Schleife). Die Schleife laut lesen: letzter Satz + erster Satz muss Sinn ergeben.

### Pips Börsenkrimi

1. **hook**: die unglaublichste Zahl oder Szene des Falls, Pip fragt naiv dazwischen, trockene Antwort.
2. **Ort und Datum** (`ort(...)`): wo, wann, wer. Ein Satz.
3. **Der Fehler**: Schritt für Schritt, jedes Bild ein Satz. Pip spielt den Händler (`hut:'headset'`).
4. **Die Eskalation**: es wird schlimmer, als man denkt. Eine überraschende Nebensache einbauen.
5. **Der Schaden**: große Zahl, Stempel, Pips trockener Satz.
6. **Merkbild**: 3 Prüffragen, die der Zuschauer selbst nutzen kann. Pip als Detektiv (`hut:'detektiv'`).
7. **cta**: `endKrimi(t,e,<nr>,[Titelzeilen],'<Neugier-Satz>')`, letzter Halbsatz führt in den Hook zurück.

Themen stehen in `faelle.json`, der Reihe nach. **Die Angaben dort sind Entwürfe: jede Zahl, jedes Datum und jeder Ablauf wird vor dem Bau mit mindestens zwei verlässlichen Quellen geprüft** (Behörde, Notenbank, Gericht, große Zeitung, Britannica). Stimmt etwas nicht, korrigieren und in `faelle.json` nachtragen, `geprueft` auf true. Ist ein Fall nicht sauber belegbar, den nächsten nehmen. Echte Personen nicht namentlich nennen und nicht zeichnen („ein Händler", „ein Fonds"), niemanden verspotten, bei lebenden Personen nur gerichtlich oder behördlich Festgestelltes. Börsennotierte Firmen dürfen genannt werden, wenn der Fall ohne sie nicht verständlich ist (VW, GameStop, T-Aktie), dann rein sachlich. Rechnet Pip mit, ist das ein „Rechenbeispiel" und steht so im Text.

### Für beide

Länge 38 bis 48 Sekunden, 13 bis 16 Sätze, davon 3 bis 5 von Pip.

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

Krimis bekommen `musik='krimi'` (dunkler, Uhrticken) und haben zusätzlich die Geräusche tipp (Schreibmaschine), stempel, alarm, kasse. „Morgen" im Ausblick ist richtig, weil jede Reihe täglich läuft.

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
- **Krimi-Bausteine aus `krimi.js`** (gehen auch in Lektionen, dort sparsam): Hintergründe `BK.nacht|rot|lampe|gruen`, dazu `lampe(W/2,1330,t)`, `boden(t,c1,c2)`, zuletzt vor Pip `korn(t)`. `stadt(t,1200,{turm:true})`, `regen(t)`, `ort(stadt,datum,u)`, `schreib(text,x,y,größe,farbe,u)`, `stempel(text,x,y,(t-C.x)/.18,{s,rot})`, `akte(...)`, `zeitung(titel,x,y,k)`, `monitor(x,y,k,t,()=>{…um 0,0, 760×440…},{bg})`, `feld(y,name,wert)`, `taste(x,y,b,h,text,druck)`, `gedraenge(t,1046,14,k)`, `bank(x,y,s,riss)`, `fass(x,y,s,farbe,text)`, `tank(x,y,b,h,füllstand,t)`, `merkbild(titel,[[text,zeit],…],t,e)` (Zeilen höchstens 24 Zeichen), `endKrimi(...)`. Pips Hüte: `hut:'detektiv'|'headset'|'krone'|'helm'`. Pro Fall mindestens ein neues, eigenes Bild zeichnen.
- Farben: `UP DN G GL IV MU`.

Jede Szene braucht Bewegung im Takt der Wörter (Cues), alle 2 bis 4 Sekunden etwas Neues, große Zahlen, ein klares Motiv statt vieler kleiner.

## 6. Prüfen, bevor etwas geplant wird

Ein Reel darf nur raus, wenn alles erfüllt ist:
- [ ] `film.py check`: `FEHLER []`, kein „TEXT RAND", kein „TEXT UNTER UNTERTITEL" bei wichtigen Texten.
- [ ] Beide Bögen **wirklich angesehen**: nichts ragt heraus, nichts verdeckt Pip, Überschrift passt zum Satz, Bild bei 0.0 s vollständig, letztes Bild gleich erstem.
- [ ] `tonpruefung.py`: 0 undeutlich. Bei PRUEFEN den gehörten Text lesen: nur andere Schreibweise ist in Ordnung (1200 statt zwölfhundert), sonst Satz umformulieren.
- [ ] Zahlen in Ton, Bild und Beschreibung sind gleich und nachgerechnet.
- [ ] Erster Satz endet vor 3.2 s (Zeile ZEIT hook h1), Merkbild vorhanden, Ausblick nennt das echte nächste Thema.
- [ ] Video 1080 × 1920, h264 und aac, 35 bis 60 s, unter 30 MB.

## 7. Beschreibung (post.json, Feld `text`)

Erste Zeile: Thema in Suchworten. Dann 2 bis 3 kurze Absätze oder eine Liste mit „›", eine Frage für die Kommentare, dann „Lektion X vom Chart-Führerschein. …Hinweis zum Beispiel… Stimmen mit KI erstellt." und „18+ | Keine Anlageberatung. Trading birgt hohe Verlustrisiken." Zuletzt höchstens 5 Hashtags, darunter #chartführerschein. Unter 1.500 Zeichen.

## 8. Hochladen und planen

1. Commit (Name PipNPips, E-Mail noreply@pipnpips.local) und Push auf main. Danach muss `https://raw.githubusercontent.com/mudassar97/instagram/main/reels/<datei>.mp4` mit 200 antworten. Geänderte Videos bekommen einen neuen Dateinamen (`-v2`), alte Adressen sind zwischengespeichert.
2. Buffer (Organisation und Kanal stehen in `state.json`): `upload_asset` mit der Adresse, bei „processing" mit `list_assets` warten bis „ready". Dann `create_post`: `schedulingType automatic`, `mode customScheduled`, `dueAt` Tag und Zeit des Platzes in Berlin (Winter +01:00, Sommer +02:00), `assets [{"video":{"id":…,"metadata":{"thumbnailOffset":300}}}]` (Offset in Millisekunden, ein Bild ohne halbe Untertitel und mit lesbarer Überschrift wählen), `metadata {"instagram":{"type":"reel","shouldShareToFeed":true,"isAiGenerated":true}}`.
3. **TikTok:** Liefert `list_channels` einen TikTok-Kanal, dessen Id als `tiktok_kanal_id` in `state.json` eintragen und jedes Reel mit derselben `video`-Asset-Id auch dort planen, zu den Zeiten aus `reels.plaetze[].tiktok`, mit `metadata {"tiktok":{"isAiGenerated":true}}`. Beschreibung kürzen auf Thema, eine Frage, Hinweis „18+ | Keine Anlageberatung" und höchstens 5 Hashtags. Schon geplante Reels nachträglich auch für TikTok planen, vergangene nicht.
4. `state.json` unter `reels` nachführen: `naechste_lektion` oder `naechster_fall` erhöhen, in `verlauf` anhängen: `{"serie":"krimi","nr":3,"datum":"2027-01-01","zeit":"12:00","video":"krimi-03.mp4","buffer_id":"…","status":"geplant","titel":"Ein Mann, eine Bank","hook_typ":"behauptung"}`. Commit und Push.
5. Im kostenlosen Buffer-Tarif sind höchstens 10 Posts pro Kanal gleichzeitig geplant. Nie mehr als 9 einplanen.

## 9. Cockpit im Artefakt füllen (nach jedem Lauf)

Der Nutzer sieht alles im Artefakt „Trading Social Manager" (Slug in `state.json` unter `reels.cockpit.slug`).

1. `list_posts` (Kanal, first 60, includeMetrics true, sort dueAt desc) mit `_save_result_to_file: true` aufrufen.
2. `python3 tools/reels/cockpit.py <gespeicherte Datei> /home/claude/cockpit "<ein Satz für den Nutzer: was heute läuft und was neu geplant ist>"`.
3. Mit den claude-artifacts-Werkzeugen (per ToolSearch: db_get, db_list, db_write, db_write_files) alle erzeugten Dateien mit `op set` hochladen. Dateiname `autopilot_status.json` gehört nach `autopilot/status`, `reels_krimi-3.json` nach `reels/krimi-3`. Vorher mit `db_list` (Sammlungen `autopilot` und `reels`) die Versionen holen und als `ifVersion` mitgeben, bei neuen Dokumenten weglassen.
4. Wunsch des Nutzers: `autopilot/wunsch` lesen. Ist `status` „offen", den Text beim Bau berücksichtigen, soweit er zu Abschnitt 3 passt, danach mit `db_write` `status` auf „erledigt" und `antwort` auf einen kurzen Satz setzen. Passt er nicht zu den Regeln, in `antwort` freundlich sagen, warum.
5. Die Seite des Artefakts selbst nie verändern.
