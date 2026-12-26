import soundfile as sf, json, os
from kokoro_onnx import Kokoro
k=Kokoro(os.path.expanduser('~/kokoro/kokoro-v1.0.onnx'),os.path.expanduser('~/kokoro/voices-v1.0.bin'))
lines=["Violence in Bhanga, Faridpur. Activists of the banned Awami League attacked Border Guard personnel.",
"From six in the morning, thousands blocked the Dhaka-Barishal and Dhaka-Khulna highways, and the expressway.",
"Around ten a.m., the upazila BNP office and a BNP leader's home were vandalised and set on fire.",
"A BGB vehicle was damaged near the Atadi flyover. Seven BGB platoons have now been deployed.",
"Follow Insight Documentary for the latest news."]
d=[]
for i,t in enumerate(lines):
  a,sr=k.create(t,voice='am_michael',speed=1.05,lang='en-us');sf.write(f'v{i}.wav',a,sr);d.append(len(a)/sr)
json.dump(d,open('dur.json','w'));print(d)
