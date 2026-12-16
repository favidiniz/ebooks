import numpy as np, sys
AX=622.0; C=(AX,718.0); RO=202.5; RI=150.5; RG=224.0
# left half geometry (image coords)
LX0,LX1=155.0,321.0           # leg x-range
leg_top_b=184.0               # leg top edge y = x + b
leg_bot_b=1198.0              # leg bottom edge y = -x + b
rc=32.0                       # bottom-left corner radius
up_b=-86.0; lo_b=154.0        # top bar edges y = x + b
cap=(271.0,335.0); 
cap_r=abs(cap[1]-cap[0]-up_b)/np.sqrt(2)  # tangent to upper line
def f(v): return f"{v:.2f}"
def line_circle(b,cx,cy,r,pick):
    # y=x+b with circle; return points sorted by x
    A=2; B=2*(b-cy)-2*cx; Cc=cx*cx+(b-cy)**2-r*r
    d=np.sqrt(B*B-4*A*Cc); xs=sorted([(-B-d)/(2*A),(-B+d)/(2*A)])
    x=xs[0] if pick=='lo' else xs[1]; return (x,x+b)
def bar(m=1):
    X=lambda x: x if m==1 else 2*AX-x
    P1=line_circle(lo_b,*cap,cap_r,'lo')          # lower edge meets cap
    T=((cap[0]+cap[1]-up_b)/2,(cap[0]+cap[1]-up_b)/2+up_b) # tangent point on upper line
    G1=line_circle(up_b,*C,RG,"lo")                # upper edge meets gap circle
    G2=line_circle(lo_b,*C,RG,'lo') if False else None
    # lower edge meets gap circle: take intersection nearer to C on left side
    G2=line_circle(lo_b,*C,RG,'lo')
    sw=1 if m==1 else 0
    d=f"M{f(X(P1[0]))},{f(P1[1])} A{f(cap_r)},{f(cap_r)} 0 0 {sw} {f(X(T[0]))},{f(T[1])} L{f(X(G1[0]))},{f(G1[1])} A{RG},{RG} 0 0 {1-sw} {f(X(G2[0]))},{f(G2[1])} Z"
    return d
def leg(m=1):
    X=lambda x: x if m==1 else 2*AX-x
    sw=1 if m==1 else 0
    # bottom-left rounded corner between left edge x=LX0 and bottom line y=-x+b
    # corner circle center: x=LX0+rc, distance to line = rc
    cx=LX0+rc; cy=leg_bot_b-cx-rc*np.sqrt(2)
    t1=(LX0,cy)
    # tangent on bottom line: foot of center on line x+y=b
    k=(cx+cy-leg_bot_b)/2; t2=(cx-k,cy-k)
    d=(f"M{f(X(LX0))},{f(LX0+leg_top_b)} L{f(X(LX0))},{f(t1[1])} A{rc},{rc} 0 0 {1-sw} {f(X(t2[0]))},{f(t2[1])} "
       f"L{f(X(LX1))},{f(leg_bot_b-LX1)} L{f(X(LX1))},{f(LX1+leg_top_b)} Z")
    return d
def svg(black='#000',ring='#8E8E93',vb=(140,210,964,812),extra=''):
    paths=f'<path fill="{black}" d="{bar(1)}"/><path fill="{black}" d="{bar(-1)}"/><path fill="{black}" d="{leg(1)}"/><path fill="{black}" d="{leg(-1)}"/>'
    rr=(RO+RI)/2; sw=RO-RI
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}">{paths}<circle cx="{C[0]}" cy="{C[1]}" r="{rr}" fill="none" stroke="{ring}" stroke-width="{sw}"/>{extra}</svg>'
if __name__=='__main__':
    open('iso_test.svg','w').write(svg(vb=(0,0,1246,1263)))
    print(bar(1));print(leg(1))
