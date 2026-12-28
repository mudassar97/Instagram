
window.draw=t=>{NOW=t;chart._pad=5;let s=ORD[0];ORD.forEach(k=>{if(t>=sc[k].t0-.14)s=k});const e=s===ORD[0]?-9:sc[s].t0-.14;x.textBaseline='alphabetic';let loop=false;
 if(s==='cta'&&t>=EP.loop){loop=true;EP.draw[ORD[0]](0,0,-9);const f=Math.max(0,.6-(t-EP.loop)*3);if(f>0){x.fillStyle=`rgba(243,215,125,${f})`;x.fillRect(0,0,W,H)}}
 else EP.draw[s](t,t-sc[s].t0,e);
 if(s!==ORD[0]&&!loop){const f=.5-(t-e)*5;if(f>0){x.fillStyle=`rgba(243,215,125,${f*.6})`;x.fillRect(0,0,W,H)}}
 x.globalAlpha=1;x.textAlign='center';F(700,30);x.fillStyle=G;x.fillText(EP.label,W/2,226);steps(t);caption(t,EP.cap&&EP.cap[s]||1118);
 const d='Keine Anlageberatung';F(600,26,'Inter');const dw=x.measureText(d).width+48;x.fillStyle='rgba(10,8,5,.6)';rr(W/2-dw/2,1625,dw,46,23);x.fill();x.fillStyle='#c0b8a4';x.textAlign='center';x.fillText(d,W/2,1657)};
window.jpg=t=>{draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)};
