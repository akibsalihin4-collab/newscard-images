// Funny stick-figure reel. draw(t) paints one 1080x1920 frame at time t (seconds).
const cv=document.querySelector('canvas'),c=cv.getContext('2d'),INK='#17110f',W=1080,H=1920,END=17.6;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>(x=cl(x),x*x*(3-2*x)),lerp=(a,b,p)=>a+(b-a)*p;
const back=x=>{x=cl(x);const s=1.9;return 1+(s+1)*(x-1)**3+s*(x-1)**2};
const rng=s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x9e3779b9|0),((s^s>>>13)>>>0)/4294967296);
let F=0;const jit=a=>(F%2?1:-1)*a;
function sh(d,f,lw=9,st=INK){const p=typeof d=='string'?new Path2D(d):d;if(f){c.fillStyle=f;c.fill(p)}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke(p)}return p}
const el=(x,y,a,b=a,r=0)=>{const p=new Path2D;p.ellipse(x,y,a,b,r,0,7);return p};
const rr=(x,y,w,h,r=12)=>{const p=new Path2D;p.roundRect(x,y,w,h,r);return p};
function ln(pts,w,col){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.lineWidth=w;c.strokeStyle=col;c.lineJoin=c.lineCap='round';c.stroke()}
function limb(pts,w,col){ln(pts,w+16,INK);ln(pts,w,col)}
function at(x,y,s,r,f,sy=s){c.save();c.translate(x,y);c.rotate(r);c.scale(s,sy);f();c.restore()}
function lg(x0,y0,x1,y1,...st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g}
function glow(x,y,r,col,a=1){c.save();c.globalCompositeOperation='screen';c.globalAlpha=a;const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function mul(col,a=1){c.save();c.globalCompositeOperation='multiply';c.globalAlpha=a;c.fillStyle=col;c.fillRect(-500,-500,W+1000,H+1000);c.restore()}
function T(s,x,y,z,col='#fff',w=800,al='center'){c.font=`${w} ${z}px Baloo`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y)}
function heart(x,y,s,col='#ff4d6d',r=0){at(x,y,s,r,()=>sh('M0 30C-60-10-45-55-18-50-6-48 0-36 0-30 0-36 6-48 18-50 45-55 60-10 0 30Z',col,7))}
function hearts(x,y,t,n=4,sp=70){for(let i=0;i<n;i++){const p=(t*.55+i/n)%1;c.globalAlpha=cl((1-p)*3)*cl(p*6);heart(x+Math.sin(i*2.4+t*2)*sp,y-p*260,.55+.5*p+(i%2)*.2,'#ff4d6d',Math.sin(t*3+i)*.2)}c.globalAlpha=1}
function breath(x,y,t,d=1){for(let i=0;i<3;i++){const p=(t*.9+i/3)%1;c.fillStyle=`rgba(255,255,255,${.6*(1-p)})`;c.fill(el(x+d*(30+p*130),y-p*50,14+p*38,10+p*28))}}
// ---------- textures ----------
const off=(w,h,f)=>{const k=document.createElement('canvas');k.width=w;k.height=h;f(k.getContext('2d'));return k};
const mott=off(W,H,g=>{const r=rng(5);for(let i=0;i<420;i++){const x=r()*W,y=r()*H,q=30+r()*170,gr=g.createRadialGradient(x,y,0,x,y,q),v=r()>.5?255:0;gr.addColorStop(0,`rgba(${v},${v},${v},.13)`);gr.addColorStop(1,`rgba(${v},${v},${v},0)`);g.fillStyle=gr;g.fillRect(x-q,y-q,2*q,2*q)}});
const grain=[1,2,3].map(s=>off(540,960,g=>{const d=g.createImageData(540,960),r=rng(s*77);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=20}g.putImageData(d,0,0)}));
// ---------- characters ----------
const SKIN='#d99a66',COLD='#a9bcc9';
function head(x,y,r,o={}){at(x,y,r/120,o.tilt||0,()=>{
  const sk=o.skin||SKIN,m=o.mood||'cold',lx=(o.look||0)*20,ly=(o.lookY||0)*14;
  if(o.cap!==0){sh('M-128 20C-140-150 140-150 128 20 128 90 90 138 0 138-90 138-128 90-128 20Z',o.capCol||'#b5342e',10);
    for(let i=-3;i<4;i++)ln([[i*30,-112+Math.abs(i)*9],[i*36,-72]],6,'#7d1f1d');
    ln([[-114,-58],[114,-58]],16,'#f0dfb8');
    at(0,-124,1,0,()=>{sh(el(0,-8,34,30),'#f0dfb8',9)});
    sh(el(lx*.4,28,96,86),sk,8)}
  else{sh(el(0,0,120),sk,10);
    if(o.fem){sh('M-122 20C-150-140-40-140 0-128 60-140 150-120 122 20 112-30 70-78 0-84-70-78-112-30-122 20Z','#1c1513',8);sh(el(lx,-26,10),'#c8242c',0)}
    else sh('M-120-10C-130-90-90-128-40-126L-20-150 0-126 30-148 45-122C100-116 128-70 120-10 96-50 60-60 30-58L0-40-20-60C-60-60-100-50-120-10Z','#1c1513',8)}
  if(o.cap!==0)for(const s of[-1,1])if(o.blush!==0)sh(el(lx+s*62,52,17,11),'rgba(214,70,60,.55)',0);
  const eye=s=>{const ex=lx+s*37,ey=16+ly;
    if(m=='happy'||m=='sleep')c.stroke((c.lineWidth=10,c.strokeStyle=INK,new Path2D(m=='happy'?`M${ex-17} ${ey+6}Q${ex} ${ey-20} ${ex+17} ${ey+6}`:`M${ex-17} ${ey-4}Q${ex} ${ey+14} ${ex+17} ${ey-4}`)));
    else{const R=m=='shock'?33:26;sh(el(ex,ey,R,R+3),'#fff',7);sh(el(ex+(o.look||0)*9,ey+(o.lookY||0)*9,m=='shock'?7:11),INK,0);
      if(m=='flat'){sh(`M${ex-32} ${ey-34}H${ex+32}V${ey-4}H${ex-32}Z`,sk,0);ln([[ex-28,ey-4],[ex+28,ey-4]],8,INK)}}
    const by=ey-42;if(m!='flat'&&m!='sleep')ln(m=='happy'?[[ex-18,by+4],[ex+18,by+4]]:m=='shock'?[[ex-18,by-14],[ex+18,by-14]]:[[ex-s*20,by-6],[ex+s*20,by+12]],9,INK);
    if(o.fem)ln([[ex+s*20,ey-8],[ex+s*36,ey-18]],6,INK)};eye(-1);eye(1);
  const mx=lx,my=72+ly;
  if(m=='cold'){const j=jit(4);sh(rr(mx-34,my-13+j,68,28,8),'#fff',7);ln([[mx-30,my+j],[mx+30,my+j]],4,INK);for(let i=-2;i<3;i++)ln([[mx+i*13,my-11+j],[mx+i*13,my+13+j]],4,INK)}
  else if(m=='shock')sh(el(mx,my+6,20,26),'#5a1a1a',7);
  else if(m=='happy')sh(`M${mx-32} ${my-10}Q${mx} ${my+46} ${mx+32} ${my-10}Z`,o.fem?'#c8242c':'#7a2323',7);
  else if(m=='flat')ln([[mx-24,my+4],[mx+24,my+4]],8,INK);
  else if(m=='sleep')sh(el(mx,my+2,11,9),'#7a2323',6);
  else {c.lineWidth=9;c.strokeStyle=INK;c.stroke(new Path2D(`M${mx-30} ${my+14}Q${mx} ${my-20} ${mx+30} ${my+14}`))}
  if(o.tache)sh(`M${mx} ${my-24}q-40-10-52 16q30 8 52-6q22 14 52 6q-12-26-52-16Z`,INK,0);
  if(o.snot){sh(`M${lx-6} 44v${o.snot}q8 12 14 0v-${o.snot}Z`,'#bfe6f5',5)}
})}
function lungi(){sh('M-92-235L92-235C112-150 112-90 104-46L-104-46C-112-90-112-150-92-235Z','#2f5f8f',10);c.save();c.clip(new Path2D('M-92-235L92-235C112-150 112-90 104-46L-104-46C-112-90-112-150-92-235Z'));for(let i=-3;i<4;i++)ln([[i*32,-240],[i*36,-40]],5,'#9fc4dd');for(let y=-205;y<-50;y+=38)ln([[-110,y],[110,y]],5,'#17395c');ln([[0,-240],[22,-46]],7,INK);c.restore()}
function feet(col=SKIN){for(const s of[-1,1]){limb([[s*42,-46],[s*42,-14]],22,col);sh(el(s*52,-4,44,17),col,8);ln([[s*52-36,8],[s*52+36,8]],12,'#5b3a24')}}
function hero(x,y,s,o={}){at(x+(o.shiv?jit(o.shiv):0),y,s,0,()=>{
  c.fillStyle='rgba(0,0,0,.35)';c.fill(el(0,8,150,24));
  feet(o.skin);lungi();const bc=o.bare?(o.skin||SKIN):'#4d7a4a';
  sh('M-78-440C-104-380-104-290-94-222H94C104-290 104-380 78-440Z',bc,10);
  if(!o.bare){for(const y of[-370,-300])ln([[-92,y],[-60,y+20],[-30,y],[0,y+20],[30,y],[60,y+20],[92,y]],9,'#f0dfb8')}
  else{ln([[-60,-430],[-30,-225]],34,'#c8322d');ln([[-60,-430],[-30,-225]],8,'#f0dfb8')}
  const A=o.arms||[[[-84,-410],[-126,-320],[40,-318]],[[84,-410],[126,-300],[-40,-280]]];
  A.forEach(p=>{limb(p,34,bc);sh(el(...p[p.length-1],24),o.skin||SKIN,8)});
  if(!o.bare){sh('M-86-446Q0-396 86-446L80-410Q0-362-80-410Z','#d9a13a',9)}
  head(0,-548,122,o)})}
function goat(x,y,s,o={}){at(x,y,s,0,()=>{const col=o.fem?'#f1e6d6':'#6b4a35';
  if(o.body!==0){for(const [i,lx] of[-70,-36,48,82].entries())limb([[lx,-90],[lx+Math.sin((o.walk||0)*14+i*1.7)*(o.walk?20:0),0]],20,col);
    sh('M-110-200C-120-90 110-90 118-190 116-250-90-260-110-200Z',col,10);sh('M116-215l44-30-14 48Z',col,8);if(o.wrap)blanket(-124,-262,252,140)}
  at(-96,-290,1,(o.tilt||0),()=>goatHead(col,o))})}
function goatHead(col,o={}){
  for(const s of[-1,1]){sh(`M${s*30}-66C${s*30}-120 ${s*64}-140 ${s*84}-128C${s*62}-112 ${s*60}-84 ${s*54}-56Z`,'#d8c59a',8);at(s*62,-34,1,s*(.35+.1*Math.sin(F*.4)),()=>sh(el(s*36,8,44,19),col,8))}
  sh('M-66-50C-60-92 60-92 66-50 66 20 44 80 0 82-44 80-66 20-66-50Z',col,10);
  sh('M-18 78Q0 150 20 78Z',o.fem?col:'#3d2a1e',7);
  for(const s of[-1,1]){if(o.happy)c.stroke((c.lineWidth=9,c.strokeStyle=INK,new Path2D(`M${s*32-14}-22Q${s*32}-44 ${s*32+14}-22`)));else{sh(el(s*32,-26,19),'#ffe9a0',7);ln([[s*32-10+(o.look||0)*5,-26],[s*32+10+(o.look||0)*5,-26]],8,INK)}if(o.fem)ln([[s*48,-38],[s*64,-50]],6,INK)}
  ln([[-9,34],[-5,40]],7,INK);ln([[9,34],[5,40]],7,INK);const ch=o.chew?Math.sin(F*.7)*7:0;ln([[-18+ch,58],[0,64],[18+ch,58]],7,o.fem?'#c8242c':INK);
  if(o.fem){sh('M-72-40C-90-130 90-130 72-40 50-78-50-78-72-40Z','#c8242c',9);ln([[-62,-62],[-30,-82],[0,-88],[30,-82],[62,-62]],7,'#f3c33b');sh(el(0,-62,9),'#f3c33b',5)}}
function blanket(x,y,w,h){const p=rr(x,y,w,h,34);sh(p,'#a92f3b',11);c.save();c.clip(p);for(let j=0;j*92<h;j++)for(let i=0;i*92<w;i++){const a=x+46+i*92,b=y+46+j*92;for(let k=0;k<5;k++)sh(el(a+Math.cos(k*1.257)*15,b+Math.sin(k*1.257)*15,11),(i+j)%2?'#f2c14e':'#f7e7cf',0);sh(el(a,b,8),'#2f6a5b',0)}c.strokeStyle='#f2c14e';c.lineWidth=12;c.strokeRect(x+22,y+22,w-44,h-44);c.fillStyle='rgba(0,0,0,.18)';c.fillRect(x,y+h*.72,w,h);c.restore();sh(p,null,11)}
// ---------- places ----------
function tree(x,y,s,col){c.fillStyle=col;c.fillRect(x-9*s,y-160*s,18*s,170*s);for(const[a,b,r]of[[0,-220,95],[-75,-170,70],[78,-175,74],[-30,-270,62],[44,-262,60]])c.fill(el(x+a*s,y+b*s,r*s))}
function palm(x,y,s,col,pot){at(x,y,s,0,()=>{ln([[0,0],[-10,-250],[14,-520]],44,INK);ln([[0,0],[-10,-250],[14,-520]],28,col);for(let i=0;i<9;i++)ln([[-14,-40-i*52],[18,-54-i*52]],5,INK);for(let i=0;i<13;i++){const a=-Math.PI*(i/12)*1.3+.47;const X=14+Math.cos(a)*220,Y=-520+Math.sin(a)*190+60;c.lineWidth=17;c.strokeStyle=INK;c.stroke(new Path2D(`M14-520Q${14+Math.cos(a)*130} ${-560+Math.sin(a)*140} ${X} ${Y}`));c.lineWidth=8;c.strokeStyle='#4f7350';c.stroke(new Path2D(`M14-520Q${14+Math.cos(a)*130} ${-560+Math.sin(a)*140} ${X} ${Y}`))}
  if(pot){sh('M40-440C20-400 30-350 66-350S112-400 92-440Z','#b4653a',8);sh(rr(44,-456,44,20,6),'#b4653a',7)}})}
function village(t,o={}){const w0=-300,ww=2600;c.fillStyle=lg(0,0,0,1150,...(o.night?['#0c1730','#1d3553','#41607a']:['#5f8fa8','#a9c4c4','#f0d3a4']));c.fillRect(w0,0,ww,1200);
  if(o.night){const r=rng(9);c.fillStyle='#fff';for(let i=0;i<70;i++){c.globalAlpha=.3+.6*r();c.fill(el(w0+r()*ww,r()*700,1.5+r()*2.5))}c.globalAlpha=1;sh(el(250,440,62),'#f6ecc4',0);glow(250,440,330,'#7d8a80')}
  else{sh(el(330,520,76),'#fff1c9',0);glow(330,520,420,'#c9a55e',.8)}
  const L=o.night?['#35536a','#264258','#182f42']:['#a6bdb6','#7fa09a','#587f77'];
  L.forEach((col,k)=>{const r=rng(20+k);for(let x=w0;x<ww+w0;x+=120+r()*110)tree(x,1010+k*42,.8+r()*.55+k*.12,col);c.fillRect(w0,890+k*50,ww,300);const g=lg(0,850,0,1080,'rgba(255,255,255,0)',o.night?'rgba(110,145,165,.5)':'rgba(240,232,212,.75)');c.fillStyle=g;c.fillRect(w0,850,ww,240)});
  c.fillStyle=lg(0,1050,0,H,...(o.night?['#2f5147','#1a3029','#101c19']:['#8fa877','#5f7d4c','#35482f']));c.fillRect(w0,1070,ww,H);
  sh('M-300 1190C200 1130 700 1160 2300 1120V1480C1500 1380 700 1420-300 1500Z',o.night?'#4a4238':'#c9a577',9);
  const r=rng(3);for(let i=0;i<70;i++){const x=w0+r()*ww,y=1500+r()*420,q=16+r()*24;ln([[x-10,y-q],[x,y],[x+3,y-q*1.4]],6,o.night?'#26463a':'#445f38')}}
function fog(t,y=1000,a=.35){for(let i=0;i<7;i++){const x=((i*330+t*(40+i*9))%2300)-300,g=c.createRadialGradient(x,0,0,x,0,420);g.addColorStop(0,`rgba(235,240,240,${a})`);g.addColorStop(1,'rgba(235,240,240,0)');c.save();c.translate(0,y+(i%3)*90);c.scale(1,.28);c.fillStyle=g;c.fillRect(x-420,-420,840,840);c.restore()}}
function fire(x,y,s,t){at(x,y,s,0,()=>{ln([[-80,10],[80,-16]],36,INK);ln([[-80,10],[80,-16]],22,'#7a4a2b');ln([[80,10],[-80,-16]],36,INK);ln([[80,10],[-80,-16]],22,'#8f5a34');const k=Math.sin(t*13)*12,q=Math.sin(t*17+1)*16;sh(`M-62-14C-80-90-30-110-24-170C10-150 ${10+k}-${190+q} ${20+k}-${214+q}C46-150 84-90 58-14Z`,'#ee6a2c',8);sh(`M-34-14C-40-60-8-80 ${k*.6}-${126+q*.6}C22-80 44-60 32-14Z`,'#ffd257',0)});glow(x,y-80*s,520*s,'#c86a22',.75+.1*Math.sin(t*19))}
function bedTop(){ // room from above
  c.fillStyle='#4b5a5f';c.fillRect(-200,-200,1480,2400);for(let i=0;i<14;i++){ln([[-200,i*150],[1300,i*150]],6,'#2c383d');for(let k=0;k<3;k++)ln([[(i%2?200:0)+k*480,i*150],[(i%2?200:0)+k*480,i*150+150]],6,'#2c383d')}
  sh(rr(120,300,840,1190,26),'#7a4a2b',13);for(const x of[150,900])for(const y of[270,1470])sh(rr(x-6,y,42,60,12),'#5b341d',10);sh(rr(160,350,760,1090,22),'#c9d6d2',10);
  c.save();c.clip(rr(160,350,760,1090,22));for(let i=0;i<9;i++)ln([[160,430+i*125],[920,430+i*125]],7,'#93b0ac');c.restore()}
function pillow(x,y,w,h=190){sh(`M${x+20} ${y+8}Q${x+w/2} ${y-14} ${x+w-20} ${y+8}Q${x+w+12} ${y+h/2} ${x+w-20} ${y+h-8}Q${x+w/2} ${y+h+14} ${x+20} ${y+h-8}Q${x-12} ${y+h/2} ${x+20} ${y+8}Z`,'#f4ead4',10)}
function thermo(x,y,v){sh(rr(x-34,y,68,430,34),'#f6eedd',10);sh(el(x,y+450,56),'#f6eedd',10);sh(el(x,y+450,38),'#d43a2f',0);const h=330*v;c.fillStyle='#d43a2f';c.fillRect(x-13,y+430-h,26,h);for(let i=0;i<8;i++)ln([[x+14,y+50+i*44],[x+30,y+50+i*44]],6,INK)}
function iceBlock(x,y,w,h){const p=new Path2D(`M${x+22} ${y+10}L${x+w-40} ${y}L${x+w} ${y+40}L${x+w-10} ${y+h}H${x}L${x+8} ${y+50}Z`);c.globalAlpha=.55;sh(p,'#a8def2',0);c.globalAlpha=1;sh(p,null,11);c.globalAlpha=.85;ln([[x+50,y+70],[x+50,y+h*.45]],18,'#fff');ln([[x+90,y+70],[x+90,y+h*.25]],14,'#fff');ln([[x+w-60,y+h*.6],[x+w-60,y+h*.85]],14,'#fff');c.globalAlpha=1}
function burst(x,y,r,p,col='#fff'){c.globalAlpha=1-p;for(let i=0;i<14;i++){const a=i*.449;ln([[x+Math.cos(a)*r*(.5+p*.6),y+Math.sin(a)*r*(.5+p*.6)],[x+Math.cos(a)*r*(.7+p),y+Math.sin(a)*r*(.7+p)]],12,col)}c.globalAlpha=1}
function tag(s,x,y,z=50,bg='#f7e7cf',col=INK,p=1,r=-.04){at(x,y,back(p),r,()=>{c.font=`800 ${z}px Baloo`;const w=c.measureText(s).width+56;sh(rr(-w/2,-z*.78,w,z*1.5,14),bg,9);T(s,0,z*.3,z,col)})}
// ---------- scenes: [start, draw(t since start, absolute t), hud] ----------
const SC=[
[0,(u,t)=>{const z=1+.05*u;c.translate(540,900);c.scale(z,z);c.translate(-540,-900);village(t);palm(150,1230,1.05,'#7b6046',1);
  const v=lerp(.85,.08,ez((u-.4)/1.7));at(925,520,1,v<.15?jit(.015):0,()=>thermo(0,0,v));
  hero(520,1300,1.12,{shiv:3+u*4,mood:'cold',snot:Math.min(15,u*10),look:.1*Math.sin(t*3)});breath(560,770,t);fog(t);
  const p=cl((u-1.25)/.35);if(u>1.25){const y=lerp(200,1290,p*p),b=p>=1?Math.exp(-(u-1.6)*9)*30*Math.abs(Math.sin((u-1.6)*22)):0;at(265,y-b,1,p<1?u*4:.1,()=>{sh(el(0,-70,48,36,.3),'#1b1b22',7);sh(el(36,-104,26),'#1b1b22',7);sh('M58-110l36 10-34 10Z','#e2a33a',5);ln([[30,-112],[42,-100]],5,'#fff');ln([[42,-112],[30,-100]],5,'#fff');iceBlock(-85,-155,190,160)});if(p>=1)burst(265,1240,110,cl((u-1.6)/.3))}},
  ['সকাল ৬:১২','শীতের গ্রাম','তাপমাত্রা ৭°','বউ: নাই']],
[2.6,(u,t)=>{const cam=lerp(0,980,ez((u-.62)/.42));c.translate(-cam,0);village(t);
  sh(rr(120,1120,820,54,10),'#8a5a35',10);for(const x of[190,850])sh(rr(x,1174,40,150,6),'#6d4426',9);
  for(const s of[-1,1])for(const k of[0,1]){const x=530+s*150+k*70-35;limb([[x,1170],[x,1280]],22,SKIN);sh(el(x+8,1290,42,16),SKIN,8)}
  blanket(270,770,520,400);const b=Math.sin(t*5)*5;head(425,690+b,118,{mood:'happy',tilt:.13,cap:0,look:.6,tache:1});head(642,700-b,112,{mood:'happy',tilt:-.13,cap:0,fem:1,look:-.6});
  sh(rr(500,900,56,60,10),'#f7e7cf',8);c.fillStyle='#8a4b22';c.fill(el(528,904,22,7));for(const x of[494,562])sh(el(x,934,24),SKIN,8);breath(520,880,t*.6,.25);hearts(530,560,t,5,150);glow(530,900,650,'#8a4a1a',.6);
  palm(1750,1230,1,'#7b6046',1);hero(1500,1300,1.12,{shiv:7,mood:u>1.05?'sad':'cold',look:u<1.3?-1:0,snot:15});
  if(u>1.0){const p=cl((u-1.0)/.25),k=Math.sin(u*14)*14;at(1500,480+k,back(p),0,()=>sh('M-34-90H34V-10H78L0 74-78-10H-34Z','#e4392f',11))}fog(t,1010,.4)},
  ['সকাল ৬:৩০','চায়ের দোকান','তাপমাত্রা ৭°','বউ: নাই']],
[4.72,(u,t)=>{c.translate(540,900);c.rotate(-.03);c.scale(1.04,1.04);c.translate(-540,-900);bedTop();pillow(330,390,420,230);
  // too-short blanket: covers feet -> covers head -> feet -> head
  const k=[[.0,0],[.55,1],[1.08,0],[1.58,1]];let p=0;for(let i=1;i<k.length;i++)if(u>k[i][0])p=lerp(k[i-1][1],k[i][1],back((u-k[i][0])/.2));
  const j=jit(4);c.save();c.translate(j,0);for(const s of[-1,1]){limb([[540+s*50,1000],[540+s*56,1300]],34,'#2f5f8f');limb([[540+s*56,1215],[540+s*58,1310]],24,SKIN);at(540+s*74,1348,1,s*.25,()=>{sh(el(0,0,36,56),SKIN,9);for(let i=-2;i<3;i++)sh(el(i*14,-50+Math.abs(i)*5,9,11),SKIN,5)})}
  sh(rr(440,640,200,390,50),'#4d7a4a',10);head(540,535,130,{mood:p>.5?'sad':'cold',lookY:p>.5?0:.5});
  const y=lerp(760,360,p);limb([[448,720],[390,y+90],[420,y+14]],32,'#4d7a4a');limb([[632,720],[690,y+90],[660,y+14]],32,'#4d7a4a');blanket(300,y,480,690);for(const x of[420,660])sh(el(x,y+10,26),SKIN,8);c.restore();
  if(p>.7){for(const s of[-1,1])ln([[540+s*170,1290],[540+s*230,1260]],12,'#dff4ff'),ln([[540+s*175,1350],[540+s*245,1350]],12,'#dff4ff');}else if(p<.3)for(const s of[-1,1])ln([[540+s*175,470],[540+s*240,430]],12,'#dff4ff'),ln([[540+s*185,540],[540+s*255,540]],12,'#dff4ff');
  tag(p>.5?'পা বাইরে!':'মাথা বাইরে!',p>.5?800:815,p>.5?1190:690,54,'#ffd257',INK,1,.08);mul('#8fa4c8',.55)},
  ['রাত ২:০০','একা বিছানায়','কম্বল: ছোট','বউ: নাই']],
[6.8,(u,t)=>{const fz=u>.98,sk=fz?COLD:SKIN;const q=fz?Math.exp(-(u-.98)*7)*22:0;c.translate(jit(q),jit(q*.6));village(t);
  sh(rr(-60,1250,1200,130,10),'#9aa19c',10);at(880,1260,1.25,0,()=>{sh(rr(-34,-330,68,330,8),'#3f7f63',10);sh(rr(-50,-370,100,60,10),'#3f7f63',10);limb([[-20,-250],[-110,-250],[-116,-205]],26,'#3f7f63');limb([[10,-350],[110,-390],[130,-250]],16,'#3f7f63')});
  const tip=ez((u-.42)/.3),up=u<.98?0:-20;
  hero(430,1310,1.12,{bare:1,shiv:fz?0:8,skin:sk,mood:fz?'shock':u>.4?'shock':'cold',cap:0,lookY:fz?0:-1,arms:[[[-84,-410],[-170,-520],[-86,-745]],[[84,-410],[170,-520],[86,-745]]]});
  at(430,430,1.1,-tip*2.3,()=>{sh('M-95-80H95L72 70H-72Z','#2f7fc1',10);sh(el(0,-80,95,22),'#bfe9f7',9)});
  if(u>.55){const p=cl((u-.55)/.35);sh(`M360 480Q430 440 500 480L${500+60*p} ${480+820*p}Q430 ${520+840*p} ${360-60*p} ${480+820*p}Z`,'rgba(150,215,240,.75)',8)}
  if(fz){iceBlock(170,400,520,930);for(let i=0;i<6;i++)sh(`M${200+i*80} 1330l18 ${50+(i*37)%40} 18-${50+(i*37)%40}Z`,'#c9eefa',7);burst(430,850,430,cl((u-.98)/.35))}fog(t,1100,.3)},
  ['সকাল ৭:০০','গোসলের যুদ্ধ','পানি: বরফ','বউ: নাই']],
[8.74,(u,t)=>{const z=1.04+.03*u;c.translate(540,850);c.rotate(.03);c.scale(z,z);c.translate(-540,-850);bedTop();pillow(190,390,330,220);pillow(560,390,330,220);
  const s=Math.sin(t*2.4)*6;
  // the bolster "wife"
  sh(rr(620,470,220,850,100),'#f4ead4',11);for(const y of[1180,1240])ln([[626,y],[834,y]],8,'#d9b98a');
  at(730,560,1,-.06,()=>{sh('M-116 40C-150-150 150-150 116 40 130 130 118 210 92 220 100 100 96-10 60-52 10-70-60-60-84-10-96 100-100 190-92 220-126 200-130 110-116 40Z','#1c1513',9);for(const e of[-1,1]){sh(el(e*36,18,17,20),INK,0);sh(el(e*36-5,11,6),'#fff',0);ln([[e*50,6],[e*66,-6]],6,INK);sh(el(e*56,56,16,10),'rgba(230,80,90,.6)',0)}sh(el(0,-20,11),'#c8242c',0);sh('M-26 74Q-12 58 0 68 12 58 26 74 0 104-26 74Z','#d2263a',6)});
  at(s*.3,s,1,0,()=>{head(400,560,126,{mood:u<1.05?'happy':'sleep',tilt:.16,look:.8});blanket(220,760,650,640);limb([[330,800],[470,850],[700,800]],36,'#4d7a4a');sh(el(712,798,27),SKIN,8)});
  hearts(560,420,t,4,120);if(u>.5)tag('কোলবালিশ বউ',700,1010,56,'#ffd257',INK,(u-.5)/.25,-.08);mul('#a9a4d4',.5);glow(560,650,600,'#6a3040',.5)},
  ['রাত ৩:০০','স্বপ্নের সংসার','কম্বল: ছোট','বউ: তুলার']],
[10.74,(u,t)=>{c.fillStyle=lg(0,0,0,H,'#17243f','#3a5a80','#17243f');c.fillRect(-200,-200,1500,2400);c.save();c.translate(540,850);c.rotate(t*.12);for(let i=0;i<24;i++){c.rotate(Math.PI/12);c.fillStyle='rgba(140,190,225,.22)';c.beginPath();c.moveTo(0,0);c.lineTo(1500,-90);c.lineTo(1500,90);c.fill()}c.restore();
  const z=1+.10*back((u-.0)/.2)+.30*back((u-.52)/.18)+.05*u;c.translate(540+jit(2),850);c.scale(z,z);c.translate(-540,-850);
  sh('M250 2100V1500C250 1230 380 1150 540 1150S830 1230 830 1500V2100Z','#4d7a4a',12);sh('M340 1120Q540 1240 740 1120L725 1215Q540 1320 355 1215Z','#d9a13a',12);head(540,840,300,{mood:'sad'});
  for(const s of[-1,1]){const p=cl(u/.7);sh(`M${540+s*92-13} 925h26l-6 ${60+130*p}q-7 16-14 0Z`,'#bfeaf8',8)}glow(540,600,700,'#28465e',.8)},
  ['সবসময়','মনের ভেতর','কষ্ট: ১০০%','বউ: নাই']],
[12.36,(u,t)=>{village(t,{night:1});const s2=u-2.38,go=ez((s2-.42)/.75);
  const gx=go*300;
  if(u<2.75){fire(190,1340,.85,t);}else fire(90,1350,.5,t);
  const cold=u>2.8;
  if(!cold){sh(rr(330,1230,560,50,10),'#8a5a35',10);at(0,Math.sin(t*5)*4,1,0,()=>{blanket(350,850,520,400);head(470,770,122,{mood:'happy',tilt:.1,look:s2>0?1:.6});at(730,775,1.25,-.08,()=>goatHead('#6b4a35',{chew:1,look:s2>0?1:-1}))});if(s2<0)hearts(600,620,t,5,140)}
  else{hero(290,1310,1.0,{shiv:6,mood:u>3.7?'flat':'shock',look:1,snot:15})}
  if(s2>0){const p=back(s2/.3);at(0,0,1,0,()=>{
     if(cold){goat(645,1310,1.12,{wrap:1,happy:1,walk:go<1?t:0,chew:1});goat(lerp(1300,880,p),1310,1.02,{fem:1,happy:1,tilt:-.1});hearts(680,850,t,5,130)}
     else at(lerp(1330,955,p),1310,1.02,0,()=>goat(0,0,1,{fem:1,look:-1}))});}
  if(u>3.75)tag('ছাগলেরও বউ আছে!',540,520,84,'#ffd257',INK,(u-3.75)/.25,-.05);
  fog(t,1080,.22);glow(250,1200,900,'#5a3012',.6)},
  ['রাত ৪:০০','আগুন পোহানো','সঙ্গী: ছাগল','বউ: নাই']]];
// caption chunks: [end, [word, start, highlighted]...] timed to the supplied voice
const CAP=[[2.6,['ওরে',.1],['ঠান্ডার',.48,1],['দিনে',1.58]],[4.6,['বউ',2.62,1],['নাই',3.18,1],['যার!',3.68]],[6.78,['অনেক',4.74],['কষ্টের',5.78,1]],[8.7,['জীবন',6.8],['তার',7.78,1]],[10.7,['বউ',8.76,1],['নাই',9.24,1],['যাহার',9.76]],[12.3,['সে',10.78],['জানে!',11.22,1]],[14.7,['ওরে',12.44],['বউ',12.76,1],['নাই',13.24,1],['যাহার',13.76]],[17.6,['সে',14.76],['জানে!',15.2,1]]];
function hud(h,u){c.fillStyle=lg(0,0,0,330,'rgba(8,10,16,.85)','rgba(8,10,16,0)');c.fillRect(0,0,W,330);T(h[0],48,128,68,'#fff',800,'left');T(h[1],50,176,36,'#e9d9b2',600,'left');
  c.font='700 36px Baloo';let x=48;h.slice(2).forEach((s,i)=>{const w=c.measureText(s).width+36,p=u<.25?.6+.4*Math.abs(Math.sin(u*25)):1;c.globalAlpha=p;const red=i==1;sh(rr(x,200,w,56,8),'rgba(8,10,16,.75)',4,red?'#ff6b5e':'#9fe08a');T(s,x+18,240,36,red?'#ff8a7e':'#bdf0ab',700,'left');x+=w+16;c.globalAlpha=1})
  T('একাকী শীত',1032,118,46,'#ffd257',800,'right');T('পর্ব ১',1032,166,36,'#fff',600,'right')}
function cap(t){const k=CAP.find(k=>t<k[0]&&t>=k[1][1]);if(!k)return;const z=118;c.font=`800 ${z}px Baloo`;const ws=k.slice(1),g=30,w=ws.map(q=>c.measureText(q[0]).width),tot=w.reduce((a,b)=>a+b,0)+g*(w.length-1),f=Math.min(1,960/tot);let x=540-tot*f/2;
  ws.forEach((q,i)=>{const cx=x+w[i]*f/2;x+=(w[i]+g)*f;if(t<q[1])return;const p=back((t-q[1])/.14),s=f*(.6+.4*p);at(cx,1500,s,0,()=>{c.font=`800 ${z}px Baloo`;c.textAlign='center';c.lineJoin='round';c.lineWidth=26;c.strokeStyle=INK;c.strokeText(q[0],0,0);c.fillStyle=q[2]?'#ffc93c':'#fff';c.fillText(q[0],0,0)})})}
function draw(t){F=Math.round(t*30);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';let s=SC[0];for(const q of SC)if(t>=q[0]-1e-6)s=q;const u=t-s[0];
  c.save();s[1](u,t);c.restore();
  c.save();c.globalCompositeOperation='soft-light';c.globalAlpha=.9;c.drawImage(mott,0,0);c.restore();
  const v=c.createRadialGradient(540,860,520,540,900,1250);v.addColorStop(0,'rgba(5,8,18,0)');v.addColorStop(1,'rgba(5,8,18,.78)');c.fillStyle=v;c.fillRect(0,0,W,H);
  c.drawImage(grain[F%3],0,0,W,H);if(u<.1&&t>.2){c.fillStyle=`rgba(255,255,255,${.35*(1-u/.1)})`;c.fillRect(0,0,W,H)}
  hud(s[2],u);cap(t)}
