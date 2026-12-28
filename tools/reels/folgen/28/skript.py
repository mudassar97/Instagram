E=dict(turn='l1',quiet=[('q1-.1','h2$')],lines=[
('hook','n','h1','Du hast drei Trades offen. Wie viele Wetten sind das?','Du hast 3 Trades offen. Wie viele Wetten sind das?',.12),('hook','p','q1','Na, drei!',None,.12),('hook','n','h2','Vielleicht nur eine.',None,.4),
('problem','n','p1','Euro, Pfund und Gold werden oft in Dollar gehandelt. Wird der Dollar stark, fallen oft alle drei.',None,.3),
('kauf','n','w1','Pip kauft alle drei. Er glaubt, so ist er sicher.',None,.1),('kauf','p','q2','Einer gewinnt immer!',None,.3),
('sturz','n','w2','Siebzehnter Juni zweitausendeinundzwanzig. Euro runter. Pfund runter. Gold runter.','17. Juni 2021. Euro runter. Pfund runter. Gold runter.',.15),
('sturz','n','w3','Dreimal achtzig Dollar. Alles weg an einem Tag.','Dreimal 80 Dollar. Alles weg an einem Tag.',.15),('sturz','p','q3','Alle drei? Echt jetzt?',None,.45),
('paar','n','l1','Das nennt man Korrelation. Zweitausendeinundzwanzig liefen Euro und Pfund an sieben von zehn Tagen in dieselbe Richtung.','Das nennt man Korrelation. 2021 liefen Euro und Pfund an 7 von 10 Tagen in dieselbe Richtung.',.35),
('teilen','n','l2','Also zählt Pip alle drei als eine Wette. Und teilt sein Risiko durch drei.','Also zählt Pip alle drei als eine Wette. Und teilt sein Risiko durch 3.',.2),
('teilen','n','l3','Gleicher Tag, gleicher Fehler. Jetzt kostet er rund achtzig Dollar statt zweihundertvierzig.','Gleicher Tag, gleicher Fehler. Jetzt kostet er rund 80 Dollar statt 240.',.35),
('vorteil','n','v1','Dein Vorteil: Ein schlechter Tag bleibt ein kleiner Verlust. Aber Achtung: Solche Zusammenhänge können sich ändern.',None,.35),
('cta','n','c1','Folg mir für Lektion neunundzwanzig. Und zähl mal deine offenen Trades.','Folg mir für Lektion 29. Und zähl mal deine offenen Trades.',.1)],
sfx=[('h2-.1','whoosh'),('h2:eine.','boom'),('p1-.25','whoosh'),('p1:Wird','boom',.6),('p1:fallen','fall',1.1),('w1-.25','whoosh'),('w1:Pip+.1','click'),('w1:kauft+.1','click'),('w1:alle+.1','click'),('w2-.25','whoosh'),('w2:Euro','boom',.6),('w2:Pfund','boom',.7),('w2:Gold','boom',.8),('w3:weg','coin'),
('l1-.28','whoosh'),('l1:sieben','chime',.7),('l2-.25','whoosh'),('l2:teilt','pop'),('l3:achtzig','chime',.7),('v1-.25','whoosh'),('v1:Aber','pop'),('c1-.25','whoosh'),('c1:zähl-.1','whoosh')],
cues=dict(eine='h2',stark='p1:Wird',fallen='p1:fallen',k1='w1:Pip+.1',k2='w1:kauft+.1',k3='w1:alle+.1',e='w2:Euro',p='w2:Pfund',g='w2:Gold',drei='w3',sieben='l1:sieben',zwei='l1:Zweitausend',teilt='l2:Und',acht='l3:Jetzt',aber='v1:Aber',zaehl='c1:zähl-.05'))
