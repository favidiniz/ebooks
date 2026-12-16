import sys,json,cv2,numpy as np
im=cv2.imread(sys.argv[1],cv2.IMREAD_UNCHANGED);sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
a=(im[:,:,3]>100).astype(np.uint8)*255
if sc!=1:a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);a=(a>127).astype(np.uint8)*255
cs,_=cv2.findContours(a,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
P=[]
for c in cs:
  if cv2.arcLength(c,True)<20:continue
  c=cv2.approxPolyDP(c,1.0,True)[:,0,:].astype(float)
  d='M%.1f %.1f'%tuple(c[0])+''.join(' L%.1f %.1f'%tuple(p) for p in c[1:])+'Z'
  P.append({'d':d,'x':float(c[:,0].mean()),'y':float(c[:,1].mean()),'len':cv2.arcLength(c.astype(np.float32),True)})
P.sort(key=lambda p:p['x'])
json.dump({'w':a.shape[1],'h':a.shape[0],'paths':P},open(sys.argv[2],'w'));print(len(P))
