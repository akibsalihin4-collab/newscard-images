// node render.js <outdir> [t1,t2,...]   stills, or all frames (4 parallel pages) when no times are given
const {chromium}=require('playwright'),fs=require('fs'),out=process.argv[2],ts=process.argv[3]&&process.argv[3].split(',').map(Number);
(async()=>{const b=await chromium.launch(),N=ts?ts.length:Math.round(17.6*30);let n=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>Promise.all(['600','700','800'].map(w=>document.fonts.load(w+' 40px Baloo','বউ'))));
while(n<N){const i=n++,d=await p.evaluate(t=>{draw(t);return cv.toDataURL('image/jpeg',.93)},ts?ts[i]:i/30);fs.writeFileSync(`${out}/${ts?'s':'f'}${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})()
