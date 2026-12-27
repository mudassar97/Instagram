function drawPip(ctx,cx,cy,sc,mood,mouth,t){ctx.save();ctx.translate(cx,cy);ctx.scale(sc,sc);const bw=150,bh=230,G='#d4af37',GL='#f3d77d',D='#3a2c0c';
  ctx.fillStyle='rgba(0,0,0,.45)';ctx.beginPath();ctx.ellipse(0,bh/2+70,95,17,0,0,7);ctx.fill();
  ctx.strokeStyle=GL;ctx.fillStyle=GL;ctx.lineWidth=10;ctx.lineCap='round';
  [-35,35].forEach(x=>{ctx.beginPath();ctx.moveTo(x,bh/2);ctx.lineTo(x,bh/2+55);ctx.moveTo(x-14,bh/2+58);ctx.lineTo(x+16,bh/2+58);ctx.stroke()});
  const A={happy:[-30,30],excited:[-120,120],shock:[-150,150],sad:[25,-25],think:[-30,200],confident:[-60,60]}[mood]||[-30,30];
  [[-1,A[0]],[1,A[1]]].forEach(([s,a])=>{const r=a*Math.PI/180,sx=s*bw/2,ex=sx+s*70*Math.abs(Math.sin(r)),ey=10+70*Math.cos(r);ctx.beginPath();ctx.moveTo(sx,10);ctx.lineTo(ex,ey);ctx.stroke();ctx.beginPath();ctx.arc(ex,ey,12,0,7);ctx.fill()});
  ctx.lineWidth=9;const sw=Math.sin(t*3)*6;[-16,0,16].forEach((dx,k)=>{ctx.beginPath();ctx.moveTo(dx,-bh/2);ctx.bezierCurveTo(dx+sw,-bh/2-30,dx*1.8+sw,-bh/2-50,dx*2.2+sw,-bh/2-70+(k%2)*12);ctx.stroke()});
  const g=ctx.createLinearGradient(-bw/2,-bh/2,bw/2,bh/2);g.addColorStop(0,GL);g.addColorStop(.55,G);g.addColorStop(1,'#a87d22');ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(-bw/2,-bh/2,bw,bh,26);ctx.fill();
  ctx.fillStyle='rgba(255,255,255,.18)';ctx.beginPath();ctx.roundRect(-bw/2+14,-bh/2+14,22,bh-60,11);ctx.fill();
  const ey=-bh/2+78,blink=((t+.7)%3.1)<.12;
  [-32,32].forEach(x=>{ctx.fillStyle='#f2ecdf';ctx.beginPath();ctx.ellipse(x,ey,26,blink?2:(mood==='shock'?38:30),0,0,7);ctx.fill();if(!blink){ctx.fillStyle='#0b0b0c';ctx.beginPath();ctx.arc(x+(mood==='think'?9:4),ey+(mood==='think'?-6:3),mood==='shock'?10:13,0,7);ctx.fill()}});
  const di={sad:12,think:6,confident:-4,excited:4}[mood]||0,lift=mood==='shock'?-14:0;ctx.strokeStyle=D;ctx.lineWidth=8;
  [-1,1].forEach(s=>{const sx=s*32,by=ey-40+lift;ctx.beginPath();ctx.moveTo(sx+s*20,by+di/2);ctx.lineTo(sx-s*20,by-di);ctx.stroke()});
  const my=ey+62,op=mood==='shock'?Math.max(mouth,.55):mouth;ctx.fillStyle=D;
  if(op>.08){ctx.beginPath();ctx.ellipse(0,my,22,22*(.35+op*.9),0,0,7);ctx.fill()}else{ctx.lineWidth=7;ctx.beginPath();if(mood==='sad')ctx.arc(0,my+24,22,-Math.PI+.4,-.4);else ctx.arc(0,my-14,24,.5,Math.PI-.5);ctx.stroke()}
  ctx.restore()}
function drawFomo(ctx,cx,cy,t){ctx.save();ctx.translate(cx,cy+Math.sin(t*5)*10);ctx.fillStyle='rgba(224,90,79,.9)';ctx.beginPath();ctx.moveTo(0,-70);for(let k=0;k<=10;k++){const a=Math.PI*k/5,r=k%2?40:70;ctx.lineTo(Math.sin(a)*r,-Math.cos(a)*r)}ctx.fill();ctx.fillStyle='#0b0b0c';[-18,18].forEach(x=>{ctx.beginPath();ctx.arc(x,-6,7,0,7);ctx.fill()});ctx.strokeStyle='#0b0b0c';ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,14,16,.2,Math.PI-.2);ctx.stroke();ctx.restore()}