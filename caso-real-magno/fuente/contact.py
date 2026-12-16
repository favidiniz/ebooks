# Hoja de contacto por lámina: 6 cuadros clave para revisar solapes, recortes y viudas.
import sys,glob,os
from PIL import Image,ImageDraw
work,out=sys.argv[1],sys.argv[2];os.makedirs(out,exist_ok=True)
for d in sorted(glob.glob(f'{work}/fr_*')):
  fs=sorted(glob.glob(d+'/*.jpg'));n=len(fs)
  idx=[int(n*p) for p in (.08,.2,.35,.5,.7)]+[n-1]
  W,H=360,450;sh=Image.new('RGB',(W*6,H+30),'white');dr=ImageDraw.Draw(sh)
  for k,i in enumerate(idx):sh.paste(Image.open(fs[i]).resize((W,H)),(k*W,30));dr.text((k*W+8,8),f'{i/30:.2f}s',fill='black')
  sh.save(f'{out}/{os.path.basename(d)}.jpg',quality=88)
print('ok')
