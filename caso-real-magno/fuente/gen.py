# Genera mockups fotorrealistas con Gemini 3 Pro Image usando el logo vectorial como referencia exacta.
# uso: python3 gen.py nombre "prompt" ref1.png [ref2.png ...]   (salida: mockups/gen/nombre_N.png)
import sys,json,base64,subprocess,os,tempfile,time
name,prompt,*refs=sys.argv[1:]
aspect=os.environ.get('AR','4:5');size=os.environ.get('SIZE','2K');model=os.environ.get('MODEL','gemini-3-pro-image')
parts=[{'text':prompt}]
for r in refs: parts.append({'inline_data':{'mime_type':'image/png' if r.endswith('png') else 'image/jpeg','data':base64.b64encode(open(r,'rb').read()).decode()}})
body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':aspect,'imageSize':size}}}
f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False);json.dump(body,f);f.close()
for attempt in range(3):
  out=subprocess.run(['curl','-s','-X','POST',f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent','-H','x-goog-api-key: dummy','-H','Content-Type: application/json','--data-binary','@'+f.name],capture_output=True,text=True).stdout
  try:d=json.loads(out)
  except Exception: print('bad',out[:300]);time.sleep(5);continue
  imgs=[p['inlineData']['data'] for c in d.get('candidates',[]) for p in c.get('content',{}).get('parts',[]) if 'inlineData' in p]
  if imgs: break
  print('noimg',json.dumps(d)[:600]);time.sleep(5)
os.makedirs('mockups/gen',exist_ok=True);k=0
while os.path.exists(f'mockups/gen/{name}_{k}.png'):k+=1
for b in imgs:
  p=f'mockups/gen/{name}_{k}.png';open(p,'wb').write(base64.b64decode(b));print(p);k+=1
