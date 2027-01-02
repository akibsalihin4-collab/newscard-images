const {chromium}=require('playwright'),fs=require('fs');const mode=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const page=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/eng.html');await p.evaluate(()=>init());return p};
const save=async(p,t,f)=>fs.writeFileSync(f,Buffer.from((await p.evaluate(t=>grab(t),t)).split(',')[1],'base64'));
if(mode==='test'){const p=await page();fs.mkdirSync('tst',{recursive:true});for(const t of process.argv[3].split(','))await save(p,+t,`tst/${(+t).toFixed(2).padStart(5,'0')}.jpg`)}
else{const [a,z]=[+process.argv[3],+process.argv[4]];const p=await page();fs.mkdirSync('out',{recursive:true});for(let i=a;i<z;i++)await save(p,i/30,`out/${String(i).padStart(5,'0')}.jpg`)}
await b.close()})().catch(e=>{console.log(String(e).slice(0,400));process.exit(1)});
