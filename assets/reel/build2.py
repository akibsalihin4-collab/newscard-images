import json,subprocess as sp,os
D=json.load(open('D.json'));F=30;T=sum(D)
css='''<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:ital,wght@0,600;0,700;0,800;0,900;1,900&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:transparent}.c{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter}
.a{position:absolute;left:60px}.tag{background:#e3261b;color:#fff;font:800 30px Inter;letter-spacing:4px;padding:8px 18px}
.big{font:400 112px/1 Anton;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6);white-space:nowrap}.r{color:#ff4a2a}
.hl{background:#e3261b;padding:6px 18px 0;box-shadow:0 12px 30px rgba(0,0,0,.5)}
.f{font:800 52px/1 Inter;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.8);white-space:nowrap}.f b{color:#ff5a3a}
.num{font:400 320px/1 Anton;color:#fff;text-shadow:0 10px 0 rgba(0,0,0,.3)}</style>'''
def H(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8">{css}</head><body><div class="c">{body}</div></body></html>'
# scenes: list of (html, anim, start)
S={0:[('<div class="a tag" style="top:1010px">BHANGA, FARIDPUR</div>','left',.3),
      ('<div class="a big r" style="top:1085px">BGB ATTACKED,</div>','up',.55),
      ('<div class="a big" style="top:1205px">BNP OFFICE</div>','up',1.4),
      ('<div class="a big hl" style="top:1325px">TORCHED</div>','pop',2.1)],
   1:[('<div style="position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(8,10,16,.92) 45%,transparent)"></div>','fade',0),
      ('<div class="a tag" style="top:300px">SINCE 6 AM</div>','left',.2),
      ('<div class="a f" style="top:380px">Thousands blocked</div>','up',.45),
      ('<div class="a f" style="top:450px">the <b>Dhaka-Barishal</b> and</div>','up',1.6),
      ('<div class="a f" style="top:520px"><b>Dhaka-Khulna</b> highways</div>','up',2.8),
      ('<div class="a f" style="top:590px">and the <b>expressway</b></div>','up',4.4)],
   2:[('<div class="a tag" style="top:1010px">AROUND 10 AM</div>','left',.2),
      ('<div class="a f" style="top:1090px">Upazila <b>BNP office</b> and</div>','up',.5),
      ('<div class="a f" style="top:1160px">a BNP leader\'s <b>home</b></div>','up',2.2),
      ('<div class="a f" style="top:1230px">vandalised and <b>set on fire</b></div>','pop',3.6)],
   3:[('<div class="a big" style="left:300px;top:1010px;font-size:110px">BGB</div>','left',.75),
      ('<div class="a big r" style="left:300px;top:1120px;font-size:110px">PLATOONS</div>','left',1.0),
      ('<div class="a f" style="top:1300px;font-size:44px">a BGB vehicle damaged</div>','up',.2),
      ('<div class="a f" style="top:1360px;font-size:44px">near the <b>Atadi flyover</b></div>','up',.6),
      ('<div class="a tag" style="top:1440px">DEPLOYED</div>','pop',4.4)],
   4:[('<img src="logo.png" style="position:absolute;left:50%;top:600px;width:260px;transform:translateX(-50%)">','pop',.1),
      ('<div style="position:absolute;left:0;right:0;top:960px;text-align:center" class="big">FOLLOW FOR</div>','up',.4),
      ('<div style="position:absolute;left:0;right:0;top:1070px;text-align:center" class="big r">DAILY NEWS</div>','up',.7),
      ('<div style="position:absolute;left:0;right:0;top:1230px;text-align:center;font:800 46px Inter;color:#fff">@insight_documentary10</div>','fade',1.1)]}
# scene 3: put the vehicle text at the start; then count-up lands with the narration "Seven BGB platoons"
S[3]=[(h,a,(st+3.6 if i<2 else st)) for i,(h,a,st) in enumerate(S[3][:2])]+S[3][2:]
jobs=[]
os.makedirs('el',exist_ok=True)
for sc,els in S.items():
  for k,(h,a,st) in enumerate(els):
    open(f'el/{sc}_{k}.html','w').write(H(h)); jobs.append(f'el/{sc}_{k}')
for n in range(1,8):
  open(f'el/n{n}.html','w').write(H(f'<div class="a num" style="top:985px">{n}</div>')); jobs.append(f'el/n{n}')
open('el/frame.html','w').write(H('<div style="position:absolute;left:0;top:330px;width:12px;height:608px;background:#e3261b"></div><div style="position:absolute;left:0;right:0;top:938px;height:6px;background:#e3261b"></div>')); jobs.append('el/frame')
open('el/end_bg.html','w').write(H('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#3a0f0f,#0b0b0d 70%)"></div>')); jobs.append('el/end_bg')
json.dump(jobs,open('jobs.json','w'))
js='''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const f of require('./jobs.json')){await p.goto('file://'+process.cwd()+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f+'.png',omitBackground:true});}await b.close()})();'''
open('shot2.js','w').write(js); sp.run('node shot2.js',shell=True,check=True)
os.system('cp logo.png el/logo.png')
photos={0:'foridpur_al_clash_261226_01.jpg',2:'foridpur_al_clash_261226_02.jpg',3:'foridpur_al_clash_261226_03.jpg'}
off=0
for i in range(5):
  Dd=D[i]; n=int(Dd*F); inputs=[]; fc=[]
  def inp(x,loop=True): inputs.append((f'-loop 1 -t {Dd} ' if loop else '')+f'-i {x}'); return len(inputs)-1
  if i in photos:
    a=inp(photos[i]); b=inp(photos[i],False)
    fc.append(f"[{a}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:2,eq=brightness=-0.3:saturation=0.8[bg]")
    fc.append(f"[{b}:v]scale=2160:1215,zoompan=z='1.04+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x608:fps={F}[fg]")
    fc.append(f"[bg][fg]overlay=x='max(0,1080-t*1080/0.28)':y=330[v0]")
    fr=inp('el/frame.png'); fc.append(f"[v0][{fr}:v]overlay=0:0[v1]"); cur='v1'
  elif i==1:
    b=inp('map.png',False)
    fc.append(f"[{b}:v]scale=2304:2880,zoompan=z='1.0+0.15*on/{n}':x='iw/2-(iw/zoom/2)':y='ih*0.55-(ih/zoom/2)':d={n}:s=1536x1920:fps={F},crop=1080:1920:228:0[v1]"); cur='v1'
  else:
    b=inp('el/end_bg.png'); fc.append(f"[{b}:v]null[v1]"); cur='v1'
  c=0
  for k,(h,an,st) in enumerate(S[i]):
    x=inp(f'el/{i}_{k}.png'); c+=1
    fc.append(f"[{x}:v]format=rgba,fade=in:st={st}:d=0.22:alpha=1[e{c}]")
    if an=='left': pos=f"x='if(lt(t,{st}),-140,min(0,-140+(t-{st})*140/0.22))':y=0"
    elif an=='up': pos=f"x=0:y='if(lt(t,{st}),70,max(0,70-(t-{st})*70/0.22))'"
    elif an=='pop': pos=f"x=0:y='if(lt(t,{st}),0,-14*sin(min(1,(t-{st})/0.3)*3.1416))'"
    else: pos="x=0:y=0"
    fc.append(f"[{cur}][e{c}]overlay={pos}[w{c}]"); cur=f'w{c}'
  if i==3:
    for m in range(1,8):
      x=inp(f'el/n{m}.png'); a0=3.6+(m-1)*0.05; a1=3.6+m*0.05 if m<7 else Dd
      fc.append(f"[{cur}][{x}:v]overlay=0:0:enable='between(t,{a0:.2f},{a1:.2f})'[q{m}]"); cur=f'q{m}'
  if i<4:
    st=inp('static.png'); fc.append(f"[{cur}][{st}:v]overlay=0:0[s0]"); cur='s0'
    fc.append(f"color=c=#e3261b:s=1080x8:d={Dd}[pb]")
    fc.append(f"[{cur}][pb]overlay=x='-1080+1080*({off}+t)/{T}':y=112[s1]"); cur='s1'
  if i>0:
    fc.append(f"color=c=white:s=1080x1920:d=0.2,format=rgba,fade=out:st=0:d=0.18:alpha=1[fl]")
    fc.append(f"[{cur}][fl]overlay=0:0:eof_action=pass[s2]"); cur='s2'
  cmd=f"ffmpeg -y {' '.join(inputs)} -filter_complex \"{';'.join(fc)}\" -map '[{cur}]' -t {Dd} -r {F} -c:v libx264 -pix_fmt yuv420p -crf 19 w_{i}.mp4"
  r=sp.run(cmd,shell=True,capture_output=True,text=True)
  if r.returncode: print(r.stderr[-1500:]); raise SystemExit
  off+=Dd
open('list2.txt','w').write(''.join(f"file w_{i}.mp4\n" for i in range(5)))
sp.run("ffmpeg -y -v error -f concat -safe 0 -i list2.txt -c copy video2.mp4",shell=True,check=True)
for i in range(5):
  sp.run(f"ffmpeg -y -v error -i v{i}.wav -af adelay=250:all=1,apad=whole_dur={D[i]} -t {D[i]} -ar 44100 -ac 2 a_{i}.wav",shell=True,check=True)
sp.run("ffmpeg -y -v error "+" ".join(f"-i a_{i}.wav" for i in range(5))+" -filter_complex concat=n=5:v=0:a=1 audio.wav",shell=True,check=True)
# audio: voice (with delays) + ducked music + sfx
sp.run("ffmpeg -y -v error -i audio.wav -i music.wav -i sfx.wav -filter_complex \"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=1.5,asplit[v][sc];[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.45[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];[2:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.7[fx];[v][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]\" -map '[a]' -t "+str(T)+" mix.wav",shell=True,check=True)
sp.run("ffmpeg -y -v error -i video2.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart demo-reel-v2.mp4",shell=True,check=True)
print('ok',T)
