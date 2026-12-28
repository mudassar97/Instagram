E=dict(turn='l1',quiet=[('q1-.1','h2$')],lines=[
('hook','n','h1','Weißt du, was ein Pip ist?',None,.12),('hook','p','q1','Na, ich!',None,.12),('hook','n','h2','Fast. Und das kostet viele richtig Geld.',None,.35),
('pip','n','p1','Ein Pip ist ein winziger Schritt im Preis. Bei Euro Dollar die vierte Stelle nach dem Komma.','Ein Pip ist ein winziger Schritt im Preis. Bei Euro/Dollar die vierte Stelle nach dem Komma.',.3),
('lot','n','p2','Ein Lot ist, wie groß du handelst. Und genau da passiert der Fehler.',None,.25),
('verlust','n','w1','Pip kauft Euro mit einem ganzen Lot. Ohne zu rechnen.',None,.1),('verlust','p','q2','Eins klingt doch klein!',None,.25),
('verlust','n','w2','Der Preis fällt um dreißig Pips. Das sind dreihundert Dollar.','Der Preis fällt um 30 Pips. Das sind 300 Dollar.',.2),('verlust','p','q3','So viel? Für so wenig?',None,.45),
('klein','n','l1','Mit einem Hundertstel davon wären es drei Dollar. Gleicher Chart, gleiche Bewegung.','Mit einem Hundertstel davon wären es 3 Dollar. Gleicher Chart, gleiche Bewegung.',.35),
('formel','n','l2','Rechne also vorher. Du willst höchstens zwanzig Dollar riskieren? Und dein Stop ist zwanzig Pips weg? Dann nimm null Komma eins Lot.','Rechne also vorher. Du willst höchstens 20 Dollar riskieren? Und dein Stop ist 20 Pips weg? Dann nimm 0,1 Lot.',.2),
('formel','n','l3','Ist er doppelt so weit weg, nimm nur die Hälfte.',None,.35),
('vorteil','n','v1','Dein Vorteil: Du riskierst immer gleich viel. Egal, wie weit der Stop weg ist.',None,.2),('vorteil','n','v2','Bei Gold rechnet jeder Broker anders. Also vorher prüfen.',None,.35),
('cta','n','c1','Folg mir für Lektion dreißig. Und jetzt mal ehrlich:','Folg mir für Lektion 30. Und jetzt mal ehrlich:',.1)],
sfx=[('h2-.1','whoosh'),('h2:kostet','boom'),('p1-.25','whoosh'),('p1:winziger','tick2'),('p1:vierte','ding'),('p2-.25','whoosh'),('p2:groß','pop'),('p2:Fehler.','boom',.6),('w1-.25','whoosh'),('w1:Lot.','click'),('w2:fällt','fall',1.2),('w2:dreihundert','boom'),
('l1-.28','whoosh'),('l1:drei','chime',.7),('l2-.25','whoosh'),('l2:zwanzig','pop'),('l2:Pips','pop'),('l2:null','chime'),('l3:Hälfte.','chime',.7),('v1-.25','whoosh'),('v2','pop'),('c1-.25','whoosh'),('c1:jetzt-.1','whoosh')],
cues=dict(kostet='h2:Und',winzig='p1:winziger',vierte='p1:vierte',gross='p2:groß',fehler='p2:Und',lot='w1:Lot.',faellt='w2:fällt',drei='w2:Das',l1='l1',d3='l1:wären',l2='l2',zwanzig='l2:Du',stop='l2:Und',nimm='l2:Dann',l3='l3',haelfte='l3:nimm',v2='v2',ehrlich='c1:jetzt-.05'))
