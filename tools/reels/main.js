
window.draw=t=>{NOW=t;chart._pad=5;let s=ORD[0];ORD.forEach(k=>{if(t>=sc[k].t0-.14)s=k});const e=s===ORD[0]?-9:sc[s].t0-.14;x.textBaseline='alphabetic';let loop=false;
 if(s==='cta'&&t>=EP.loop){loop=true;EP.draw[ORD[0]](0,0,-9);const f=Math.max(0,.6-(t-EP.loop)*3);if(f>0){x.fillStyle=`rgba(243,215,125,${f})`;x.fillRect(0,0,W,H)}}
 else EP.draw[s](t,t-sc[s].t0,e);
 if(s!==ORD[0]&&!loop){const f=.5-(t-e)*5;if(f>0){x.fillStyle=`rgba(243,215,125,${f*.6})`;x.fillRect(0,0,W,H)}}
 x.globalAlpha=1;x.textAlign='center';F(700,30);x.fillStyle=G;x.fillText(EP.label,W/2,226);steps(t);caption(t,EP.cap&&EP.cap[s]||1118);
 const d='Keine Anlageberatung';F(600,26,'Inter');const dw=x.measureText(d).width+48;x.fillStyle='rgba(10,8,5,.6)';rr(W/2-dw/2,1625,dw,46,23);x.fill();x.fillStyle='#c0b8a4';x.textAlign='center';x.fillText(d,W/2,1657)};
window.jpg=t=>{draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)};

// Pruefung: Text ausserhalb des Bildes oder unter dem Untertitel
window.pruefe=t=>{const o=x.fillText,R=[];window.CAP=null;x.fillText=function(s,X,Y){if(x.globalAlpha>.5&&String(s).trim()&&!/^[$¥€?]$/.test(s)){const m=x.measureText(s),M=x.getTransform(),q=(a,b)=>[M.a*a+M.c*b+M.e,M.b*a+M.d*b+M.f],p=[q(X-m.actualBoundingBoxLeft,Y-m.actualBoundingBoxAscent),q(X+m.actualBoundingBoxRight,Y+m.actualBoundingBoxDescent)];R.push([String(s),Math.min(p[0][0],p[1][0]),Math.min(p[0][1],p[1][1]),Math.max(p[0][0],p[1][0]),Math.max(p[0][1],p[1][1]),window.CAP?1:0])}return o.apply(x,arguments)};draw(t);x.fillText=o;const F_=[];R.forEach(r=>{if(r[1]<8||r[3]>W-8)F_.push('RAND '+r[0]);if(CAP&&!r[5]&&r[1]<CAP[2]&&r[3]>CAP[0]&&r[2]<CAP[3]-4&&r[4]>CAP[1]+4)F_.push('UNTER UNTERTITEL '+r[0])});return F_};
