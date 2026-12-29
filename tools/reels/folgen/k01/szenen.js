const YEN='610.000';
// Orderfenster im Monitor; q = Fortschritt des Tauschs 0..1
function order(t,q,o={}){tx('VERKAUFEN',0,-150,70,'#ff7a70');feld(-46,'Anzahl');feld(82,'Preis');const a=io(q),b=Math.sin(a*Math.PI)*120,s=60,f=q>=1?'#ff7a70':'#8fe3c8';F(800,s);
 if(o.z1!==false)tx(q>=1?YEN:'1',320-(q>0&&q<1?b:0),-28+(q<1?128*a:0),q>=1?84:s+10*Math.sin(a*Math.PI),f,'right');
 if(o.z2!==false)tx(q>=1?'1 Yen':YEN+' Yen',320-(q>0&&q<1?b*2.2:0),100-(q<1?128*a:0),q>=1?84:s+10*Math.sin(a*Math.PI),f,'right');
 card(-150,150,300,72,'#c2343f',16);tx('SENDEN',0,200,44,'#fff')}
const EP={label:'PIPS BÖRSENKRIMI · FALL 1',loop:C.denn,draw:{
hook(t){const n=t>C.nein-.05,l=t>C.loesch-.35&&!n;x.drawImage(BK.rot,0,0);lampe(W/2,1330,t,460,.4);boden(t,'#1b0c0f','#271216');x.save();cam(1,W/2,960,hit(t,C.mio,18)+hit(t,C.nein,16),t);
 tx('−300 Mio. $',W/2,610,152,'#ff5a66');const p=t<C.mio?0:Math.max(0,1-(t-C.mio)/.3);
 if(!l&&!n)taste(W/2,860,520,230,'ENTER',p||(.5+.5*Math.sin(t*9))*.3);else taste(W/2,860,560,230,'LÖSCHEN',l?Math.max(0,1-Math.abs(t-C.loesch-.05)/.15):0,'#f3d77d');
 if(t>C.mio&&!n)for(let i=0;i<14;i++){const u=t-C.mio,q=-Math.PI/2+(i-6.5)*.21,v=720+(i*137%5)*120;x.save();x.translate(W/2+Math.cos(q)*v*u,860+Math.sin(q)*v*u+1150*u*u);x.rotate(t*5+i);card(-44,-24,88,48,'#2f9e6d',8,'#8fe3c8');tx('$',0,14,38,'#d8fff0');x.restore()}
 stempel('GEHT NICHT',W/2,860,(t-C.nein)/.18,{s:104});x.restore();korn(t);
 pip(W/2,1424,1,n?'sad':t>C.mio?'shock':'think',t,{look:[.1,-1],sweat:t>C.mio,hut:'headset'});vign(.35*hit(t,C.mio,1,1));head(n?'Löschen? Abgelehnt':'1 Tippfehler',n?C.nein-.05:-1,t,['tippfehler','abgelehnt'],'#ff7a70',90)},
tokio(t,u,e){x.drawImage(BK.nacht,0,0);x.save();cam(1.02+.03*io(u/3),W/2,960);stadt(t,1210,{turm:true});x.restore();regen(t,.25);boden(t);ort('Tokio','8. Dezember 2005',u-.05);
 if(t>C.firma-.05)at(370,850,(t-C.firma+.05)/.3,()=>{x.scale(.74,.74);monitor(0,0,1,t,()=>{tx('NEU AN DER BÖRSE',0,-120,58,'#8fe3c8');x.strokeStyle='#8fe3c8';x.lineWidth=14;x.lineJoin='round';x.beginPath();const q=clamp((t-C.firma)/1.1);[[-320,150],[-210,90],[-120,120],[0,20],[90,60],[200,-40],[320,-60]].forEach(([a,b],i)=>{if(i/6<=q)i?x.lineTo(a,b):x.moveTo(a,b)});x.stroke()})});
 korn(t);pip(W/2+150,1424,1,'happy',t,{pop:e,look:[-.5,-1],hut:'detektiv'});head('Der teuerste Tippfehler',e,t,['tippfehler'],GL,72)},
auftrag(t,u,e){x.drawImage(BK.nacht,0,0);lampe(W/2,1330,t);boden(t);monitor(W/2,760,1,t,()=>order(t,0,{z1:t>C.eine-.05,z2:t>C.preis-.05}));korn(t);
 pip(W/2,1424,1,'confident',t,{pop:e,look:[.1,-1],hut:'headset'});head('Verkauf genau 1 Aktie',e,t,['1'],GL,82)},
fehler(t,u,e){const j=t>C.jetzt-.05,q=(t-C.tausch)/.65,k=t>K.q2.t0-.1;x.drawImage(j?BK.rot:BK.nacht,0,0);lampe(W/2,1330,t);boden(t,j?'#1b0c0f':undefined,j?'#271216':undefined);x.save();cam(1,W/2,960,hit(t,C.tausch+.6,20)+hit(t,C.yen,10),t);monitor(W/2,760,1,t,()=>order(t,q),{bg:j?'#1c0b0e':'#0a1510'});x.restore();korn(t);
 if(k)at(W/2+270,1270,(t-K.q2.t0+.1)/.25,()=>{x.rotate(.12);card(-150,-62,300,124,DN,20);tx('1 Yen!',0,24,72,'#fff')});
 pip(W/2,1424,1,k?'excited':j?'shock':'happy',t,{pop:e,look:[.1,-1],sweat:j&&!k,hut:'headset'});head(j?'610.000 Aktien für je 1 Yen':'Er vertauscht 2 Felder',j?C.jetzt-.05:e,t,j?['610.000','1','yen']:['vertauscht'],'#ff7a70',j?70:78)},
zuviel(t,u,e){const n=t>C.nur-.05;x.drawImage(BK.rot,0,0);lampe(W/2,1330,t);boden(t,'#1b0c0f','#271216');const h=ease(u/.8);
 card(PX,PY,PW,PH,'rgba(8,6,8,.55)',26);x.fillStyle=DN;rr(190,1010-500*h,300,500*h,10);x.fill();tx('angeboten',340,1062,44,IV,'center',700);if(h>.7)tx(YEN,340,490,84,'#ff8a90');
 x.fillStyle=UP;const g=n?ease((t-C.nur)/.4):0;rr(590,1010-12*g,300,Math.max(.1,12*g),4);x.fill();tx('gab es wirklich',740,1062,44,IV,'center',700);big('14.500',740,930,96,'#5fe3bd',(t-C.nur+.05)/.25);big('42 mal zu viel',740,640,56,GL,(t-C.nur-.65)/.25);korn(t);
 pip(W/2,1424,1,'think',t,{pop:e,look:[n?.6:-.6,-1],hut:'detektiv'});head(n?'Nur 14.500 Aktien':'So viele gab es gar nicht',n?C.nur-.05:e,t,['14.500','nicht'],GL,78)},
sturm(t,u,e){const b=t>C.bank-.05,n=t>C.nein2-.03;x.drawImage(BK.rot,0,0);boden(t,'#1b0c0f','#271216');x.save();cam(1,W/2,900,(b?2:7)+hit(t,C.nein2,20),t);
 monitor(W/2,b?690:660,b?1:1,t,()=>{if(b){tx('STOPP',0,10,190,n?'#6b7282':'#f3d77d');tx(n?'nicht möglich':'Auftrag löschen …',0,110,56,n?'#ff7a70':'#8fe3c8')}else{tx('1 Yen',0,40,210,'#ff7a70');tx('ZU VERKAUFEN',0,150,64,'#8fe3c8')}},{bg:n?'#1c0b0e':'#0a1510'});stempel('NEIN',W/2,700,(t-C.nein2)/.18,{s:170,rot:-.1});x.restore();
 if(!b)gedraenge(t,1046,14,u/.55);korn(t);if(n)vign(.4*hit(t,C.nein2,1,1.2),'255,71,87');
 pip(W/2,1424,1,n?'shock':b?'think':'shock',t,{pop:e,sweat:true,look:[.1,-1],hut:'headset'});head(n?'Der Computer sagt Nein':b?'Die Bank will stoppen':'Alle greifen zu',n?C.nein2-.03:b?C.bank-.05:e,t,['nein','stoppen','alle'],'#ff7a70',78)},
schaden(t,u,e){const s=t>C.vierzig-.1,q=io((t-C.vierzig+.1)/.9),r=clamp((t-C.schaden)/1.4),k=t>K.q3.t0-.1;x.drawImage(BK.nacht,0,0);stadt(t,1210,{c:'#0a1019'});regen(t);boden(t);x.save();cam(1,W/2,900,hit(t,C.vierzig,20),t);bank(W/2,1085,1.2,r);
 if(s)at(W/2,770,(t-C.vierzig+.1)/.25,()=>{card(-440,-110,880,216,'rgba(12,6,7,.94)',34,'#ff4757');tx('−'+Math.round(40*q)+' Mrd. Yen',0,6,122,'#ff5a66');tx('über 300 Millionen Dollar',0,72,50,IV,'center',700)});else for(let i=0;i<9;i++){const p=(u*.9+i/9)%1;x.save();x.translate(150+i*97,1130-p*700);x.rotate(Math.sin(t*3+i)*.3);x.globalAlpha=1-p;card(-46,-26,92,52,'#2f9e6d',8,'#8fe3c8');tx('¥',0,15,40,'#d8fff0');x.restore()}x.restore();korn(t);
 pip(W/2,1424,1,k?'sad':'shock',t,{pop:e,sweat:!k,look:[.1,-1],hut:'headset',arms:k?[-30,150]:undefined});head(s?'Der Schaden':'Alles teuer zurückkaufen',s?C.vierzig-.1:e,t,['schaden','teuer'],'#ff7a70',82)},
regel(t,u,e){const v=t>C.v1-.05;x.drawImage(BK.lampe,0,0);lampe(W/2,1330,t);boden(t,'#1a140b','#241b0e');korn(t);merkbild('VOR JEDEM KLICK',[['Kaufen oder verkaufen?',Math.max(C.r1,e+.25)],['Wie viele?',C.r2],['Zu welchem Preis?',C.r3]],t,e);
 pip(W/2,1424,1,v?'confident':'happy',t,{pop:e,look:[.2,-1],arms:v?undefined:[-30,150],hut:'detektiv'});head(v?'3 Sekunden schützen dich':'Prüf immer 3 Dinge',v?C.v1-.05:e,t,['3'],GL,78)},
cta(t,u,e){endKrimi(t,e,2,['Öl für','minus 37 Dollar'],'Wer kaufte, bekam Geld dazu.')}}};
