"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
three 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==24
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/3.6)
    if i>=24:
        txt(640,185,'The room that lost a dimension',62,ice,'t')
        txt(640,286,'Yuqi Meng    /    Poincaré exposition    /    v1.0.0',30,mint,'b')
        txt(640,389,'Proof by Grigori Perelman, building on Richard Hamilton',27)
        txt(640,440,'AI-assisted text, diagrams, code and synthetic narration',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Volume.lean',28,gold)
        return im
    title=['The room that lost a dimension','A one-metre loop','Two faces, one surface','Reachable within one metre','Slice the ball','A disk at height z','Count every point once','How much survives?','At small scales','At large scales','Try doubling the radius','A flat metric can hide a loop','Magnify the whole room','Zoom near a singularity','Ricci flow on a round 3-sphere','A family of different rooms','No local collapsing','What might a zoom reveal?','Surgery on a neck','Controlled continuation','Finite extinction','Rebuild the starting space','Which loops survive?','The Poincaré theorem'][i]
    txt(62,48,'POINCARÉ     /     '+['THE ROOM','THE SCALE','THE PROOF'][i//8],21,mint,'b','lm')
    txt(1217,48,'%02d    /    24'%(i+1),21,mist,'b','rm')
    txt(60,123,title,51,ice,'t','lm')
    if i<=13 or i==15:
        R=171;L=1
        if i==8:L=1+1.6*v
        if i==9:L=2.6-2.4*v
        if i==10:L=0.2-0.1*v
        if i==12:R=95+85*v
        if i==15:L=1.9-1.8*v
        u=min(1,L/2);F=(3*u-u**3)/2
        x,y=332,364
        D.ellipse((x-R,y-R,x+R,y+R),fill=rail,outline=mist,width=2)
        h=int(R*u)
        if i in (4,5):h=R
        for j in range(-h,h+1):
            dx=math.sqrt(max(0,R**2-j**2))
            line(x-dx,y+j,x+dx,y+j,'#166764',1)
        if i not in (4,5):
            for j in (-1,1):line(95,y+j*R*L/2,571,y+j*R*L/2,gold,3)
        if i in (1,2,4,5):
            z=R*(.5-((s/3.5)%1)) if i<4 else R*.86*math.cos(s*.76)
            dx=math.sqrt(R**2-z**2)
            if i>=4:
                line(x,y+z,x+dx,y+z,gold,4);line(x,y,x+dx,y+z,ice,3);line(x,y,x,y+z,ice,3)
            D.ellipse((x-10,y+z-10,x+10,y+z+10),fill=gold)
        a,b,d={0:('Flat in every direction','68.75%','of the usual ball volume'),1:('Vertical period','L = 1 m','Side view through the centre'),2:('The gold lines match','z  ≡  z + L','Horizontal directions are infinite'),3:('Radius r = 1 m','L = 1 m','Choose the shortest vertical route'),4:('Slice height z','−r  ≤  z  ≤  r','A disk shown edge-on'),5:('Disk area','π (r² − z²)','radius² + z² = r²'),6:('Nearest copy','|z|  ≤  L/2','The boundary has zero volume'),7:('V = 11π/12   •   V₀ = 4π/3','V / V₀ = 11/16','Integrate from −1/2 to 1/2'),8:('L / r = %.2f'%L,'%.2f%%'%(100*F),'Full volume when 2r ≤ L'),9:('L / r = %.2f'%L,'%.2f%%'%(100*F),'V = πL(r² − L²/12) for 2r ≥ L'),10:('Start at r = 5L','V(2r) / V(r) ≈ 4.01','A Euclidean ball would give 8'),11:('Everywhere flat','Rm = 0','A short loop can reduce volume'),12:('Scale L and r together','F = 11/16','Length ratio L/r stays fixed'),13:('Curvature multiplied by s⁻²','V / r³ unchanged','Scale every length by s'),15:('Vary the initial metric','L / r = %.2f'%L,'Each flat metric is stationary')}[i]
        txt(875,258,a,30,mist);txt(875,363,b,37,gold);txt(875,477,d,26,mint,'b')
    elif i==14:
        R=173*math.sqrt(1-.995*smooth(s/7))
        D.ellipse((335-R,360-R,335+R,360+R),outline=mint,width=6)
        D.ellipse((335-R,360-.3*R,335+R,360+.3*R),outline=mint,width=2)
        txt(859,271,'∂g / ∂t = −2 Ric',43)
        txt(859,374,'radius² = 1 − 4t',40,gold)
        txt(859,475,'Schematic    •    0 ≤ t < 1/4',26,mist)
    elif i in [17,18,19]:
        gap=(0 if i==17 else v if i==18 else 1)*79
        for sign in [-1,1]:
            for j in range(0,391,15):
                x=640+sign*(j+gap);h=69+j**2/2300
                D.ellipse((x-21,335-h,x+21,335+h),outline=mint if j else gold,width=3)
            if i==19:
                x=640+sign*gap
                D.arc((x-66,266,x+66,404),90 if sign>0 else -90,270 if sign>0 else 90,fill=gold,width=5)
        txt(640,534,['A neck model    •    each ring represents a 2-sphere','Cut through a 2-sphere    •    separate the ends','Cap both openings    •    restart the flow'][i-17],28,gold)
    else:
        a,b,d={16:('Fixed flow  •  finite time  •  controlled scales','|Rm| ≤ r⁻²    ⇒    V ≥ κ r³','Schematic smooth theorem    /    precise hypotheses in essay'),20:('Closed and simply connected','No components left','Perelman’s extinction theorem'),21:('Connected sums of','S³ / Γ     and     S² × S¹','The surgery history supplies this list'),22:('van Kampen’s theorem','π₁(M # N) ≅ π₁(M) ∗ π₁(N)','Each factor injects into the free product'),23:('Trivial fundamental group','S³ # S³ ≅ S³','Every closed simply connected 3-manifold is a 3-sphere')}[i]
        txt(640,237,a,34,mist);txt(640,356,b,48,gold);txt(640,485,d,29,mint,'b')
    line(63,595,1217,595);line(63,595,63+1154*t/168,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(25):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a][3:a]concat=n=3:v=0:a=1,apad=whole_dur=175[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','175','Film.mp4'],stdin=sp.PIPE)
for i in range(175*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
