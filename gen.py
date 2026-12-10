# Disegna icona (icon.svg) e banner Fire TV (banner.svg) di LOST82 TV
import random, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def bolt(x0,y0,x1,y1,rnd,disp,depth=0):
    pts=[(x0,y0),(x1,y1)]
    d=disp
    for _ in range(6):
        new=[pts[0]]
        for (ax,ay),(bx,by) in zip(pts,pts[1:]):
            mx,my=(ax+bx)/2,(ay+by)/2
            nx,ny=-(by-ay),(bx-ax); L=math.hypot(nx,ny) or 1
            o=rnd.uniform(-d,d); new+= [(mx+nx/L*o,my+ny/L*o),(bx,by)]
        pts=new; d*=0.55
    return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts), pts

def bolts(cx,cy,R,n,seed,disp,a0=0,a1=2*math.pi):
    rnd=random.Random(seed); out=[]
    for i in range(n):
        a=a0+(a1-a0)*(i+rnd.uniform(0.1,0.9))/n; r=R*rnd.uniform(0.7,1.1)
        d,pts=bolt(cx+rnd.uniform(-10,10),cy+rnd.uniform(-10,10),cx+math.cos(a)*r,cy+math.sin(a)*r,rnd,disp)
        out.append(d)
        # branch
        bx,by=pts[len(pts)//2]; b=a+rnd.uniform(-0.8,0.8)
        d2,_=bolt(bx,by,bx+math.cos(b)*r*0.4,by+math.sin(b)*r*0.4,rnd,disp*0.4); out.append(d2)
    return out

def bolt_svg(paths,w):
    s=""
    for p in paths:
        s+=f'<path d="{p}" fill="none" stroke="#7fd4ff" stroke-width="{w*3}" stroke-linejoin="round" opacity="0.55" filter="url(#glow)"/>'
        s+=f'<path d="{p}" fill="none" stroke="#ffffff" stroke-width="{w}" stroke-linejoin="round"/>'
    return s

def figure(x,y,s,flip=False):
    # hooded figure: hood+shoulders silhouette, smooth white mask with eye slits
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    return f'''<g transform="{t}">
  <path d="M-95,170 C-95,90 -70,60 -55,40 C-70,10 -62,-60 0,-78 C62,-60 70,10 55,40 C70,60 95,90 95,170 Z" fill="#0b0a1e"/>
  <path d="M-48,30 C-60,-10 -52,-58 0,-66 C52,-58 60,-10 48,30 C35,48 -35,48 -48,30 Z" fill="#05040f"/>
  <path d="M-34,-2 C-36,-38 -22,-52 0,-54 C22,-52 36,-38 34,-2 C32,26 18,40 0,42 C-18,40 -32,26 -34,-2 Z" fill="url(#mask)"/>
  <path d="M-26,-12 Q-15,-21 -4,-12 Q-15,-7 -26,-12 Z" fill="#05040f"/>
  <path d="M26,-12 Q15,-21 4,-12 Q15,-7 26,-12 Z" fill="#05040f"/>
  <path d="M-27,-26 L-6,-23" stroke="#4a5170" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M27,-26 L6,-23" stroke="#4a5170" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M0,-6 L-3,8 L2,9" stroke="#aab2c8" stroke-width="1.6" fill="none" stroke-linecap="round"/>
  <path d="M-9,22 L9,22" stroke="#05040f" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M-95,170 C-95,100 -60,70 -30,62 L0,90 L30,62 C60,70 95,100 95,170 Z" fill="#14112e" opacity="0.9"/>
</g>'''

def racks(x0,x1,ytop,ybot,seed,rw=46,gap=6,op=0.92):
    rnd=random.Random(seed); out=''
    x=x0
    while x<x1:
        h=(ybot-ytop)*rnd.uniform(0.82,1.0); y=ybot-h
        out+=f'<rect x="{x}" y="{y:.0f}" width="{rw}" height="{h:.0f}" rx="3" fill="url(#rack)" stroke="#2c3f7a" stroke-width="1.5" opacity="{op}"/>'
        u=y+8
        while u<ybot-10:
            out+=f'<rect x="{x+5}" y="{u:.0f}" width="{rw-10}" height="7" rx="1.5" fill="#0d1636" stroke="#24336a" stroke-width="0.8"/>'
            for k in range(3):
                c=rnd.choice(['#38f5ff','#38f5ff','#4dff9a','#ff4fd8','#1d2a55'])
                out+=f'<circle cx="{x+rw-9-k*5}" cy="{u+3.5:.0f}" r="1.5" fill="{c}"/>'
            u+=11
        x+=rw+gap
    return out

DEFS='''<defs>
 <linearGradient id="rack" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#121a3d"/><stop offset="1" stop-color="#0a1030"/></linearGradient>
 <radialGradient id="bg" cx="50%" cy="45%" r="70%">
  <stop offset="0" stop-color="#ff7ad9"/><stop offset="0.28" stop-color="#b04be0"/>
  <stop offset="0.6" stop-color="#3a2a9c"/><stop offset="1" stop-color="#070a24"/></radialGradient>
 <linearGradient id="mask" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9d1e6"/></linearGradient>
 <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffffff"/><stop offset="0.45" stop-color="#bfe6ff"/><stop offset="0.5" stop-color="#2b4c8c"/>
  <stop offset="0.75" stop-color="#9fd3ff"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
 <linearGradient id="hot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd1f4"/><stop offset="1" stop-color="#ff3fb4"/></linearGradient>
 <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
 <filter id="tglow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
</defs>'''

# ICON 512
ic=f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{DEFS}'
ic+='<clipPath id="rc"><rect width="512" height="512" rx="90"/></clipPath><g clip-path="url(#rc)"><rect width="512" height="512" fill="url(#bg)"/>'
ic+=bolt_svg(bolts(256,230,330,8,7,60,math.pi*1.05,math.pi*1.95),2.6)
ic+=racks(-10,520,150,512,3)
ic+='<circle cx="256" cy="210" r="90" fill="#ffffff" opacity="0.35" filter="url(#glow)"/>'
ic+=figure(168,305,1.3)+figure(344,305,1.3,True)
ic+='<text x="256" y="492" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="64" fill="#ff3fb4" opacity="0.8" filter="url(#tglow)">LOST82</text>'
ic+='<text x="256" y="492" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="64" fill="url(#chrome)" stroke="#0b1640" stroke-width="2">LOST82</text>'
ic+='</g></svg>'
open('icon.svg','w').write(ic)

# BANNER 1280x720 (Fire TV banner ratio 16:9)
W,H=1280,720
bn=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}'
bn+=f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
bn+=bolt_svg(bolts(400,330,520,10,21,90,math.pi*1.0,math.pi*2.0),3)
grid=''
for i in range(-14,15):
    grid+=f'<line x1="{640+i*40}" y1="560" x2="{640+i*260}" y2="720" stroke="#ff3fb4" stroke-width="2" opacity="0.5"/>'
for k,y in enumerate([560,575,595,622,660,710]):
    grid+=f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="#ff3fb4" stroke-width="2" opacity="0.5"/>'
bn+=grid
bn+=racks(-10,1290,250,560,9,rw=52)
bn+='<circle cx="420" cy="320" r="150" fill="#ffffff" opacity="0.3" filter="url(#glow)"/>'
bn+=figure(290,470,1.8)+figure(510,470,1.8,True)
for dy,col in [(0,'#ff3fb4')]:
    bn+=f'<text x="950" y="370" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="140" fill="{col}" opacity="0.85" filter="url(#tglow)">LOST82</text>'
bn+='<text x="950" y="370" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="140" fill="url(#chrome)" stroke="#0b1640" stroke-width="3">LOST82</text>'
bn+='<text x="950" y="480" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-style="italic" font-size="110" fill="url(#hot)" stroke="#3a0a3a" stroke-width="2">TV</text>'
bn+='</svg>'
open('banner.svg','w').write(bn)
