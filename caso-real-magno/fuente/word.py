import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
CY=409.0
def f(v): return f"{v:.2f}"
def M():
    return "M92,283 L135,283 L240.5,387.5 L346,283 L389,283 L389,537 L338,537 L338,361 L240.5,456 L143,361 L143,537 L92,537 Z"
def A(c=576.0):
    return f"M{c-21.5},283 L{c+21.5},283 L{c+162},537 L{c+106},537 L{c},346 L{c-106},537 L{c-162},537 Z"
def N():
    return "M1066,283 L1112,283 L1286,460 L1286,283 L1337,283 L1337,537 L1291,537 L1117,360 L1117,537 L1066,537 Z"
def G(cx=880.5,cy=CY,Ro=137.0,Ri=88.5,bt=387.0,bb=435.0,cut=-45):
    a=np.radians(cut);po=(cx+Ro*np.cos(a),cy+Ro*np.sin(a));pi=(cx+Ri*np.cos(a),cy+Ri*np.sin(a))
    xo=cx+np.sqrt(Ro**2-(bt-cy)**2); xi=cx+np.sqrt(Ri**2-(bb-cy)**2)
    return (f"M{f(po[0])},{f(po[1])} A{Ro},{Ro} 0 1 0 {f(xo)},{f(bt)} L{f(cx)},{f(bt)} L{f(cx)},{f(bb)} L{f(xi)},{f(bb)} "
            f"A{Ri},{Ri} 0 1 1 {f(pi[0])},{f(pi[1])} Z")
def O(cx=1537.0,cy=CY,Ro=160.0,Ri=110.0):
    return (f"M{cx-Ro},{cy} a{Ro},{Ro} 0 1 0 {2*Ro},0 a{Ro},{Ro} 0 1 0 {-2*Ro},0 Z "
            f"M{cx-Ri},{cy} a{Ri},{Ri} 0 1 1 {2*Ri},0 a{Ri},{Ri} 0 1 1 {-2*Ri},0 Z")
def tagline(text="ACCESORIOS APPLE",x0=245,x1=1481,base=686,cap=57,wght=500):
    ft=TTFont(f'../fonts/Montserrat-{wght}.ttf');gs=ft.getGlyphSet();cmap=ft.getBestCmap()
    upm=ft['head'].unitsPerEm;capH=ft['OS/2'].sCapHeight;s=cap/capH
    names=[cmap[ord(ch)] for ch in text]
    # ink extents
    from fontTools.pens.boundsPen import BoundsPen
    adv=[gs[n].width*s for n in names]
    bp=BoundsPen(gs);gs[names[0]].draw(bp);lsb0=bp.bounds[0]*s
    bp=BoundsPen(gs);gs[names[-1]].draw(bp);rs_last=bp.bounds[2]*s
    natural=sum(adv[:-1])+rs_last-lsb0
    track=(x1-x0-natural)/(len(names)-1)
    out=[];x=x0-lsb0
    for n,a in zip(names,adv):
        p=SVGPathPen(gs);tp=TransformPen(p,(s,0,0,-s,x,base));gs[n].draw(tp);out.append(p.getCommands());x+=a+track
    return " ".join(out),track
def word_paths(wght=500):
    t,tr=tagline(wght=wght)
    return [M(),A(),G(),N(),O()],t
if __name__=='__main__':
    import cairosvg,io
    from PIL import Image
    o=np.array(Image.open('../drive/LOGO/letras_negro').convert('RGBA'))[...,3]>128
    for w in [400,500,600]:
        L,t=word_paths(w)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1774 887">'+''.join(f'<path d="{d}"/>' for d in L)+f'<path d="{t}"/></svg>'
        open(f'word_{w}.svg','w').write(svg)
        n=np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=1774,output_height=887))).convert('RGBA'))[...,3]>128
        top=slice(0,600);bot=slice(600,887)
        print(w,'IoU top',round((n[top]&o[top]).sum()/(n[top]|o[top]).sum(),4),'IoU tag',round((n[bot]&o[bot]).sum()/(n[bot]|o[bot]).sum(),4),'ink ratio tag',round(n[bot].sum()/o[bot].sum(),3))
        if w==500:
            vis=np.zeros(n.shape+(3,),np.uint8)+255;vis[o&~n]=[255,0,0];vis[n&~o]=[0,120,255];vis[n&o]=[40,40,40]
            Image.fromarray(vis).resize((887,443)).save('word_diff.png')

BOX=[(245,303),(333,386),(418,471),(507,549),(584,628),(662,723),(758,805),(843,855),(891,951),(984,1028),(1108,1166),(1200,1245),(1281,1327),(1362,1403),(1439,1481)]
def tagline2(text="ACCESORIOS APPLE",base=686,cap=57,wght=650):
    from fontTools.pens.boundsPen import BoundsPen
    ft=TTFont(f'../fonts/Montserrat-{wght}.ttf');gs=ft.getGlyphSet();cmap=ft.getBestCmap()
    s=cap/ft['OS/2'].sCapHeight;out=[];i=0
    for ch in text:
        if ch==' ':continue
        n=cmap[ord(ch)];bp=BoundsPen(gs);gs[n].draw(bp);b=bp.bounds
        cxg=(b[0]+b[2])/2*s;x=(BOX[i][0]+BOX[i][1])/2-cxg;i+=1
        p=SVGPathPen(gs);tp=TransformPen(p,(s,0,0,-s,x,base));gs[n].draw(tp);out.append(p.getCommands())
    return " ".join(out)
