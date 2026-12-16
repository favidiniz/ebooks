import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import iso,word
iso.leg_bot_b=1200.0
RING=(iso.RO+iso.RI)/2; RSW=iso.RO-iso.RI
def iso_g(k='#000',ring='#8E8E93'):
    return (f'<g class="iso"><path class="bar barL" fill="{k}" d="{iso.bar(1)}"/><path class="bar barR" fill="{k}" d="{iso.bar(-1)}"/>'
            f'<path class="leg legL" fill="{k}" d="{iso.leg(1)}"/><path class="leg legR" fill="{k}" d="{iso.leg(-1)}"/>'
            f'<circle class="ring" cx="{iso.C[0]}" cy="{iso.C[1]}" r="{RING}" fill="none" stroke="{ring}" stroke-width="{RSW}"/></g>')
def word_g(k='#000',tag=True,ocol=None):
    L=word.word_paths()[0];names=['M','A','G','N','O']
    s=''.join(f'<path class="L L{n}" fill="{(ocol if (n=="O" and ocol) else k)}" d="{d}"/>' for n,d in zip(names,L))
    if tag: s+=f'<path class="tag" fill="{k}" d="{word.tagline2(wght=650)}"/>'
    return f'<g class="word">{s}</g>'
# bounding boxes in source coords
ISO=(155,226,1089,1007)   # x0,y0,x1,y1
WRD=(92,248,1698,686)
def wrap(inner,vb): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>'
def iso_svg(k='#000',ring='#8E8E93',pad=0): x0,y0,x1,y1=ISO;return wrap(iso_g(k,ring),f'{x0-pad} {y0-pad} {x1-x0+2*pad} {y1-y0+2*pad}')
def word_svg(k='#000',tag=True,pad=0):
    x0,y0,x1,y1=WRD; y1=y1 if tag else 568
    return wrap(word_g(k,tag),f'{x0-pad} {y0-pad} {x1-x0+2*pad} {y1-y0+2*pad}')
def stacked_svg(k='#000',ring='#8E8E93'):
    # from original: iso width 719 @ x285,y177 ; word width 990 @ x142,y835
    si=719/(ISO[2]-ISO[0]); sw=990/(WRD[2]-WRD[0])
    gi=f'<g transform="translate({637-(ISO[0]+ISO[2])/2*si:.2f},{177-ISO[1]*si:.2f}) scale({si:.5f})">{iso_g(k,ring)}</g>'
    gw=f'<g transform="translate({142-WRD[0]*sw:.2f},{835-WRD[1]*sw:.2f}) scale({sw:.5f})">{word_g(k)}</g>'
    return wrap(gi+gw,'142 177 990 '+f'{835+(WRD[3]-WRD[1])*sw-177:.1f}')
def horiz_svg(k='#000',ring='#8E8E93'):
    si=376/(ISO[2]-ISO[0]); sw=759/(WRD[2]-WRD[0])
    gi=f'<g transform="translate({59-ISO[0]*si:.2f},{440-ISO[1]*si:.2f}) scale({si:.5f})">{iso_g(k,ring)}</g>'
    gw=f'<g transform="translate({488-WRD[0]*sw:.2f},{547-WRD[1]*sw:.2f}) scale({sw:.5f})">{word_g(k)}</g>'
    return wrap(gi+gw,f'59 440 {1247-59} {(ISO[3]-ISO[1])*si:.1f}')
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for nm,k,r in [('negro','#000','#8E8E93'),('blanco','#FFF','#FFF')]:
        open(f'{out}/magno_isotipo_{nm}.svg','w').write(iso_svg(k,r))
        open(f'{out}/magno_letras_{nm}.svg','w').write(word_svg(k))
        open(f'{out}/magno_logotipo_{nm}.svg','w').write(stacked_svg(k,r))
        open(f'{out}/magno_variacion_{nm}.svg','w').write(horiz_svg(k,r))
    print('ok')
