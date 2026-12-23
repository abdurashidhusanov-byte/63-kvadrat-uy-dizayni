import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT=sys.argv[1]; S='A' if OUT=='D' else OUT; LX=OUT=='D'; EMPTY=bool(os.environ.get('EMPTY'))                       # A minimal, B neo, C budget
views=sys.argv[2].split(','); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 1440; SPP=int(sys.argv[4]) if len(sys.argv)>4 else 96
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
A,BB,C=S=='A',S=='B',S=='C'; H=2.7
pick=lambda a,b,c:{'A':a,'B':b,'C':c}[S]
# ---------- materials
WALL=pick('#ece7de','#e3ddd2','#ffffff')
mat('ceil','#f7f5f1',.9); mat('white','#f3f1ec',.45); mat('gloss','#f6f5f2',.15); mat('black','#1d1c1b',.4); mat('blackg','#0c0d0f',.08,coat=.5); mat('steel','#b9b9b7',.25,1)
mat('chrome','#dcdcdc',.06,1); mat('mirror','#f4f4f4',.01,1)
if C: mat('wall','#ffffff',.92,tex='wp_warm',size=(.8,.8),bump=.12); mat('wall2','#ffffff',.92,tex='wp_sand',size=(.8,.8),bump=.12)
else: mat('wall',WALL,.88,fuzz=60); mat('wall2',pick('#ddd5c8','#cfc8bb','#fff'),.88,fuzz=60)
mat('acc',**pick(dict(c='#ffffff',tex='ven_lite',size=(2.6,1.0),rot=1,rough=.55),dict(c='#a9b0a8',rough=.8),dict(c='#ffffff',tex='wp_leaf',size=(2.3,2.3),rough=.9)))
mat('acc_bed',**pick(dict(c='#c9bba8',rough=.85,fuzz=40),dict(c='#9fa8a6',rough=.8),dict(c='#ffffff',tex='wp_fan',size=(1.5,1.5),rough=.9)))
mat('acc_kid',**pick(dict(c='#c3cbc4',rough=.88),dict(c='#b9c4c8',rough=.85),dict(c='#ffffff',tex='mural',size=(3.02,2.72),rough=.9)))
mat('floor',**pick(dict(tex='oak_light',size=(2.3,1.9),rough=.42,bump=.12,rot=1),dict(tex='herring',size=(1.0,1.0),rough=.36,bump=.12),dict(tex='oak_lam',size=(2.5,1.75),rough=.45,bump=.1,rot=1)))
mat('tilef',**pick(dict(tex='stone',size=(1.2,.6),rough=.4),dict(tex='marble',size=(1.2,.6),rough=.14),dict(tex='concrete',size=(1.2,.6),rough=.42)))
mat('tilew',**pick(dict(tex='travert',size=(1.2,.6),rough=.4),dict(tex='marble',size=(1.2,.6),rough=.14),dict(tex='concrete',c='#fbf8f2',size=(.6,.3),rough=.3)))
mat('tilea',**pick(dict(tex='stone',c='#e9e2d6',size=(1.2,.6),rough=.5),dict(c='#ffffff',tex='metro',size=(.6,.6),rough=.12),dict(tex='sage',size=(.9,.9),rough=.18,bump=.2)))
mat('splash',**pick(dict(tex='travert',size=(2.4,1.2),rough=.35),dict(tex='slab',size=(2.2,1.1),rough=.12),dict(tex='metro',size=(.8,.8),rough=.18,bump=.2)))
mat('low',pick('#c4b9a8','#7b8a86','#93a08f'),pick(.6,.45,.4));mat('front',pick('#d9d2c6','#eae6dd','#f3f1ec'),pick(.6,.45,.4)); mat('front2',**pick(dict(tex='ven_lite',size=(2.2,.9),rot=1,rough=.5),dict(c='#7b8a86',rough=.45),dict(tex='ven_oak',size=(2.2,.9),rot=1,rough=.5)))
mat('top',**pick(dict(tex='travert',size=(2.4,1.2),rough=.35),dict(tex='slab',size=(2.2,1.1),rough=.12),dict(tex='ven_oak',size=(2,.8),rough=.4)))
mat('wood',**pick(dict(tex='ven_lite',size=(1.8,.7),rough=.5),dict(tex='ven_walnut',size=(1.8,.7),rough=.35),dict(tex='ven_oak',size=(1.8,.7),rough=.5)))
mat('metal',pick('#22211f','#b08d57','#2a2a29'),pick(.45,.24,.5),pick(.3,1,.2))
mat('sofa',pick('#cfc6b8','#6f7f7c','#b9b2a5'),.95,sheen=pick(.2,.8,.1),fuzz=pick(260,90,300)); mat('sofa2',pick('#b7ab99','#d9d1c4','#8b9a8c'),.95,sheen=.3,fuzz=260)
mat('pil1',pick('#8f8371','#c9a26b','#6f8374'),.95,sheen=.4,fuzz=200); mat('pil2',pick('#ede7dc','#ebe5da','#e9dfc9'),.95,sheen=.2,fuzz=260); mat('pil3',pick('#5b5349','#465854','#c08a5c'),.95,sheen=.4,fuzz=200)
mat('chair',pick('#c8bca9','#ddd5c8','#a9b3a6'),.92,sheen=.4,fuzz=240); mat('linen',pick('#f1ede5','#f3f0ea','#f4f1ea'),.95,sheen=.2,fuzz=120); mat('throw',pick('#a3937d','#7d8c89','#8ca08f'),.97,sheen=.4,fuzz=160)
mat('head',pick('#b9aa95','#c9c0b2','#b7ad9b'),.93,sheen=.6,fuzz=220)
mat('rug',pick('#d9d1c3','#cdc6b9','#cfc8ba'),1,fuzz=90,sheen=.3); mat('rug2',pick('#bfb4a2','#8d9793','#a3ae9f'),1,fuzz=90)
mat('drape',pick('#cfc3b1','#8e9a97','#bcb59f'),.95,sheen=.3,fuzz=200); sheer('tulle','#faf8f4'); glass('glass'); glass('smoke','#a9a49d')
mat('leaf','#4d6b43',.55,sheen=.1); mat('pot',pick('#d8d0c4','#efe9df','#c9a184'),.7); mat('soil','#3a2e25',1)
mat('kid1',pick('#93a596','#8fa3ab','#7f9aa0'),.95,fuzz=200); mat('kid2',pick('#d0a98a','#d5b48f','#d8b06c'),.95,fuzz=200)
mat('lamp','#ffe2bd',.5,emit_=9); mat('globe','#ffe9cd',.4,emit_=4.5); mat('led','#ffdcae',.5,emit_=5); mat('shade','#fbeeda',.9,emit_=.9)
if LX:   # D: luxury look on a budget. Same shapes as A, dark wood + brass + marble-look tile
    mat('wall','#ddd3c5',.9,fuzz=60);mat('wall2','#d2c6b6',.9,fuzz=60)
    mat('acc','#ffffff',.42,tex='ven_walnut',size=(2.6,1.0),rot=1);mat('front2','#ffffff',.42,tex='ven_walnut',size=(2.2,.9),rot=1);mat('wood','#ffffff',.38,tex='ven_walnut',size=(1.8,.7))
    mat('acc_bed','#a8968a',.88,fuzz=60);mat('acc_kid','#b9b3a4',.88)
    mat('floor','#e4d6c6',.4,tex='oak_lam',size=(2.5,1.75),bump=.1,rot=1);mat('tilef','#ffffff',.14,tex='marble',size=(1.2,.6));mat('tilew','#ffffff',.14,tex='marble',size=(1.2,.6));mat('tilea','#c9bcae',.3,tex='stone',size=(1.2,.6))
    mat('splash','#ffffff',.12,tex='slab',size=(2.2,1.1));mat('top','#ffffff',.12,tex='slab',size=(2.2,1.1))
    mat('front','#d8cdbf',.5);mat('low','#ffffff',.42,tex='ven_walnut',size=(2.2,.9),rot=1);mat('metal','#b08d57',.24,1);mat('black','#8c6c3f',.28,1)
    mat('sofa','#a59282',.95,sheen=.5,fuzz=140);mat('sofa2','#7d6a5d',.95,sheen=.5,fuzz=200);mat('chair','#b98f6a',.9,sheen=.5,fuzz=200);mat('head','#8f7b6c',.93,sheen=.7,fuzz=160)
    mat('pil1','#5d4439',.95,sheen=.5,fuzz=200);mat('pil3','#b98f6a',.95,sheen=.5,fuzz=200);mat('throw','#8f7b6c',.97,sheen=.5,fuzz=160);mat('drape','#9c8878',.95,sheen=.4,fuzz=200);mat('rug','#cfc3b4',1,fuzz=90);mat('kid1','#7f8f88',.95,fuzz=200);mat('kid2','#c39a78',.95,fuzz=200)
WARM=pick((1,.94,.86),(1,.93,.84),(1,.95,.88))
EXTRA=1
# ---------- shell
def wallbox(*a): col('walls'); B(*a,M['ceil'])
X0,X1,X2,XE=0,3.51,3.66,6.76; YE=9.88; O=.28
wallbox(-O,-O,0,0,YE+.42,H); wallbox(0,YE,0,XE,YE+.42,H)
wallbox(0,-O,0,.52,0,H); wallbox(1.49,-O,0,XE,0,H); wallbox(.52,-O,2.1,1.49,0,H)
wins=[(.40,1.22,.02,2.25),(1.91,2.74,.85,2.25),(3.80,5.30,.85,2.25),(7.62,9.10,.85,2.25)]
wallbox(.3,-.60,-.1,1.7,-.5,H);wallbox(.3,-.55,-.1,1.7,-.02,.0);wallbox(.3,-.55,2.3,1.7,-.27,2.4);wallbox(.25,-.6,-.1,.31,-.27,2.4);wallbox(1.69,-.6,-.1,1.75,-.27,2.4)
y=-O
for a,b,s,t in wins:
    wallbox(XE,y,0,XE+.42,a,H); wallbox(XE,a,0,XE+.42,b,s); wallbox(XE,a,t,XE+.42,b,H); y=b
wallbox(XE,y,0,XE+.42,YE+.42,H)
def pv(x0,x1,ys,doors):   # vertical wall
    y=ys[0]
    for a,b in doors: wallbox(x0,y,0,x1,a,H); wallbox(x0,a,2.1,x1,b,H); y=b
    wallbox(x0,y,0,x1,ys[1],H)
def ph_(y0,y1,xs,doors):
    x=xs[0]
    for a,b in doors: wallbox(x,y0,0,a,y1,H); wallbox(a,y0,2.1,b,y1,H); x=b
    wallbox(x,y0,0,xs[1],y1,H)
pv(X1,X2,(0,8.42),[(2.44,3.29),(5.09,5.94)]); pv(1.63,1.78,(0,2.33),[]); ph_(2.18,2.33,(1.78,X1),[(2.62,3.42)])
ph_(3.40,3.55,(X2,XE),[]); ph_(6.55,6.70,(X2,XE),[]); ph_(8.27,8.42,(0,X1),[(2.56,3.41)]); wallbox(0,2.03,0,.52,2.33,H); wallbox(1.59,5.63,0,2.05,6.10,H)
D={'k':(2.44,3.29),'c':(5.09,5.94)}
R=dict(hall=(0,0,1.63,2.33),bath=(1.78,0,3.51,2.18),kit=(3.66,0,XE,3.40),kid=(3.66,3.55,XE,6.55),liv=(0,2.33,3.51,8.27),bed=(3.66,6.70,XE,YE),dress=(0,8.42,3.66,YE))
def floor(r,m):
    x0,y0,x1,y1=R[r]; col('floor'); B(x0-.08,y0-.08,-.05,x1+.08,y1+.08,0,M[m])
floor('kid','floor');floor('bed','floor');floor('liv','floor');floor('hall','tilef' ); 
col('floor')
floor('kit','floor' if A and not LX else 'tilef'); floor('bath','tilef'); B(-.1,8.35,-.05,3.66,YE+.1,.001,M['floor']); B(0,8.42,-.05,.92,YE,.004,M['tilef'])
col('ceil'); B(-O,-O,H,XE+.42,YE+.42,H+.1,M['ceil'])
# door thresholds
def liner(r,side,m,ops=(),z0=0,z1=H,t=.006,a=None,b=None):
    x0,y0,x1,y1=R[r]; col('walls'); vert=side in'WE'; s0,s1=(y0,y1) if vert else (x0,x1)
    if a is not None: s0,s1=a,b
    def P(u,v,za,zb):
        if v-u<.001 or zb-za<.001: return
        if side=='W': B(x0,u,za,x0+t,v,zb,M[m])
        if side=='E': B(x1-t,u,za,x1,v,zb,M[m])
        if side=='N': B(u,y0,za,v,y0+t,zb,M[m])
        if side=='S': B(u,y1-t,za,v,y1,zb,M[m])
    p=s0
    for (u,v,sl,tp) in ops:
        P(p,u,z0,z1); P(u,v,z0,min(sl,z1)); P(u,v,max(tp,z0),z1); p=v
    P(p,s1,z0,z1)
kd=(2.44,3.29,0,2.1);cd=(5.09,5.94,0,2.1);bd=(2.62,3.42,0,2.1);md=(2.56,3.41,0,2.1);ed=(.52,1.49,0,2.1)
liner('hall','W','wall');liner('hall','E','wall');liner('hall','N','wall',[ed])
liner('liv','W','acc' if C else 'wall');liner('liv','E','wall',[kd,cd]);liner('liv','N','wall',[bd],a=1.63,b=3.51);liner('liv','S','acc' if not C else 'wall',[md])
liner('kit','N','wall');liner('kit','W','wall',[kd]);liner('kit','S','wall2');liner('kit','E','wall',wins[:2])
liner('kid','N','wall');liner('kid','S','acc_kid' if not C else 'wall');liner('kid','W','wall',[cd]);liner('kid','E','wall' if not C else 'wall',wins[2:3])
if C: liner('kid','N','acc_kid',t=.008)
elif 1: liner('kid','N','acc_kid',t=.008,z1=1.25); liner('kid','S','wall',t=.008,z0=1.25)
liner('bed','S','acc_bed');liner('bed','N','wall');liner('bed','E','wall',wins[3:]);liner('bed','W','wall',a=6.7,b=8.42)
liner('dress','S','wall');liner('dress','N','wall',[md],a=.92,b=3.66);liner('dress','W','tilew');liner('dress','N','tilew',a=0,b=.92);liner('dress','S','tilew',a=0,b=.92,t=.008)
for s in'NE': liner('bath',s,'tilew')
liner('bath','W','tilea');liner('bath','S','tilew',[bd])
# box shaft in bathroom
col('walls'); B(1.78,0,0,2.79,.36,H,M['tilea']); 
def skirt(r,side,ops=(),a=None,b=None):
    h=pick(.06,.12,.07); n=len(COL[0].objects)
    liner(r,side,'wall' if A else 'white',[(u,v,0,0) for u,v in ops],0,h,.014 if not BB else .018,a,b)
for r,s,o in[('hall','E',()),('liv','W',()),('liv','E',(D['k'],D['c'])),('liv','N',((2.55,3.49),)),('liv','S',((2.49,3.48),)),('kid','N',()),('kid','S',()),('kid','E',()),('kid','W',((5.02,6.01),)),('bed','S',()),('bed','N',()),('bed','E',()),('kit','S',()),('kit','E',((.4,1.22),))]:
    skirt(r,s,o,*( (1.63,3.51) if (r,s)==('liv','N') else (None,None)))
def cornice():
    for r in('hall','liv','kit','kid','bed'):
        x0,y0,x1,y1=R[r]; y1=8.27 if r=='liv' else y1
        for d,h in((.09,.03),(.06,.06),(.03,.10)):
            for q in((x0,y0,x1,y0+d),(x0,y1-d,x1,y1),(x0,y0,x0+d,y1),(x1-d,y0,x1,y1)):
                if r=='bed' and q[0]==x0 and q[2]==x0+d: q=(x0,y0,x0+d,8.42)
                if r=='hall' and q[1]==y1-d: continue
                B(q[0],q[1],H-h,q[2],q[3],H,M['white'],.004)
def frame(side,pos,a,b,z0,z1,w=.035,t=.018,m='white'):  # wall moulding; side normal
    def P(u,v,za,zb):
        if side in'WE': 
            s=1 if side=='W' else -1; B(pos,u,za,pos+s*t,v,zb,M[m],.006)
        else:
            s=1 if side=='N' else -1; B(u,pos,za,v,pos+s*t,zb,M[m],.006)
    P(a,b,z0,z0+w);P(a,b,z1-w,z1);P(a,a+w,z0,z1);P(b-w,b,z0,z1)
if BB:
    col('ceil'); cornice(); col('walls')
    def pan(side,pos,a,b,n,gap=.12,m='wall'):
        w=(b-a-gap*(n+1))/n
        for i in range(n):
            u=a+gap+i*(w+gap); frame(side,pos,u,u+w,.98,2.42,m='white'); frame(side,pos,u,u+w,.22,.80,m='white')
        P=(pos,a,.88,pos+(.025 if side=='W' else -.025),b,.92) if side in'WE' else (a,pos,.88,b,pos+(.025 if side=='N' else -.025),.92)
        B(*P,M['white'],.006)
    pan('W',.006,2.4,8.2,5); pan('E',3.504,3.4,5.0,2);pan('E',3.504,6.05,8.2,2);pan('S',8.264,.0,2.45,2);pan('S',9.874,3.72,6.7,3);pan('N',6.706,3.72,6.7,3);pan('S',3.394,3.72,6.7,3);pan('E',1.624,.05,.66,1,.08);pan('E',1.624,1.44,2.28,1,.08);pan('W',3.666,6.75,8.35,1)
if LX:   # slatted MDF panels: behind the sofa and beside the headboard
    k=0
    while .03+k*.06<2.44: B(.03+k*.06,8.235,.06,.03+k*.06+.034,8.264,H-.01,M['acc'],.004); k+=1
    for a,b in((3.68,4.30),(6.02,6.72)):
        k=0
        while a+k*.06+.034<b: B(a+k*.06,9.845,0,a+k*.06+.034,9.874,H-.01,M['acc'],.004); k+=1
    B(2.47,8.25,.0,2.485,8.264,H-.01,M['metal'])
# doors
def door(x,y,r,w=.85,m=None,front=False,both=True):
    m=m or M[pick('wall2' if 0 else 'white','white','white')]
    if front: m=M['front2']
    with at(x,y,r):
        c=M['white'] if not A else M['white']; k=pick(.035,.08,.07)
        for s in(-1,1):
            yy=s*.075
            B(-w/2-k+.01,yy,0,-w/2+.02,yy+s*.014,2.1+k-.02,c,.003);B(w/2-.02,yy,0,w/2+k-.01,yy+s*.014,2.1+k-.02,c,.003);B(-w/2-k+.01,yy,2.08,w/2+k-.01,yy+s*.014,2.1+k-.01,c,.003)
        B(-w/2,-.075,0,-w/2+.02,.075,2.1,c);B(w/2-.02,-.075,0,w/2,.075,2.1,c);B(-w/2,-.075,2.08,w/2,.075,2.1,c)
        B(-w/2+.02,-.022,.006,w/2-.02,.022,2.08,m,.002)
        for s in(-1,1):
            if BB:
                for z0,z1 in((.18,.80),(.92,1.95)):
                    for q in((-w/2+.13,z0,w/2-.13,z0+.02),(-w/2+.13,z1-.02,w/2-.13,z1),(-w/2+.13,z0,-w/2+.15,z1),(w/2-.15,z0,w/2-.13,z1)): B(q[0],s*.022,q[1],q[2],s*.032,q[3],m,.004)
            if C: B(-w/2+.16,s*.0225,.25,w/2-.16,s*.0235,1.9,M['wall2'] if 0 else m)
            cyl(w/2-.09,0,0,0.001,.001,m)
            rod((w/2-.085,s*.02,1.0),(w/2-.085,s*.065,1.0),.009,M['metal']);rod((w/2-.085,s*.065,1.0),(w/2-.2,s*.065,1.0),.009,M['metal'])
col('doors')
door(3.585,2.865,90); door(3.585,5.515,90); door(3.02,2.255,0,.80); door(2.985,8.345,0)
with at(1.005,-.14): 
    B(-.485,-.03,0,.485,.03,2.1,M['front2'],.004); rod((-.4,.03,1.0),(-.4,.075,1.0),.01,M['metal']);rod((-.4,.075,1.0),(-.27,.075,1.0),.01,M['metal']); B(-.44,.03,1.15,-.38,.036,1.27,M['metal'],.002)
    if BB: 
        for z0,z1 in((.2,.85),(1.4,1.95)): frame('N',.03,-.34,.34,z0,z1,.02,.01,'front2')
# windows
col('win')
for i,(a,b,s,t) in enumerate(wins):
    x=XE+.24; f=M['white']; w=.055
    for q in((a,b,s,s+w),(a,b,t-w,t),(a,a+w,s,t),(b-w,b,s,t)): B(x,q[0],q[2],x+.07,q[1],q[3],f,.004)
    if i in(2,3): c=(a+b)/2; B(x,c-.05,s,x+.07,c+.05,t,f,.004)
    if i==0: B(x,a,.75,x+.07,b,.82,f,.004); B(x+.02,a,s,x+.05,b,.76,f)
    B(x+.03,a+w,s+w,x+.035,b-w,t-w,M['glass'])
    if i: B(XE-.03,a-.03,s-.025,XE+.25,b+.03,s,M['white' if not A else 'white'],.006)
    if i>1:
        rw=1.0; c=(a+b)/2
        for k in range(12): B(XE-.10,c-rw/2+k*.082,.12,XE-.03,c-rw/2+k*.082+.074,.62,M['gloss'],.012)
# balcony hint
B(XE+.42,.0-.3,-.1,XE+1.5,1.7,-.02,M['tilef'])
# ---------- lamps
col('lights')
def spot(x,y,e=16,r=.036,aim=None):
    if A or r>.036: cyl(x,y,H-.004,H+.02,r+.012,M['white']); cyl(x,y,H-.006,H+.0,r-.006,M['lamp'])
    elif BB: cyl(x,y,H-.008,H,r+.016,M['metal']); cyl(x,y,H-.010,H,r-.006,M['lamp'])
    else: cyl(x,y,H-.01,H,r+.014,M['white']); cyl(x,y,H-.012,H,r-.002,M['lamp'])
    light('SPOT',x,y,H-.03,e,WARM,.03,spot=95,blend=.8,aim=aim)
SP=dict(hall=[(1.05,.55),(1.05,1.35),(1.05,2.1)],bath=[(2.23,.85),(3.12,.85),(2.23,1.75),(3.12,1.65)],
 kit=[(4.55,.95),(5.45,.95),(6.3,.95),(4.55,2.6)],
 liv=[(.45,2.9),(3.05,2.9),(.45,3.95),(3.05,3.95),(.45,5.05),(3.05,5.05),(.45,6.45),(3.05,6.45),(.45,7.8),(1.75,7.95),(3.05,7.8)],
 kid=[(4.15,4.35),(4.15,5.05),(4.15,5.75),(6.3,5.05)],bed=[(4.0,7.15),(5.2,7.05),(6.35,7.15)],dress=[(.45,8.95),(1.45,8.87),(2.35,8.87),(3.2,8.87)])
for r,l in SP.items():
    for p in l: spot(*p,e={'bath':14,'hall':15}.get(r,13))
def fill(r,e,h=2.6,s=.6):
    x0,y0,x1,y1=R[r]; light('AREA',(x0+x1)/2,(y0+y1)/2,h,e,WARM,(x1-x0)*s,(y1-y0)*s)
for r,e in dict(hall=16,bath=18,kit=34,liv=62,kid=32,bed=30,dress=22).items(): fill(r,e)
for a,b,s,t in wins: light('AREA',XE+.20,(a+b)/2,(s+t)/2,42*(b-a)*(t-s),(.86,.93,1),(b-a),t-s,aim=(0,(a+b)/2,(s+t)/2-.35))
def globe(x,y,z,r,e,stem=True,m='globe'):
    sph(x,y,z,r,M[m]); light('POINT',x,y,z-r-.02,e,WARM,r)
def pend(x,y,z,kind,e=20):
    cyl(x,y,H-.03,H,.055,M['metal']); rod((x,y,z),(x,y,H),.003,M['metal'])
    if kind=='dome': lathe(x,y,[(.015,z+.16),(.05,z+.15),(.11,z+.10),(.155,z),(.150,z),(.10,z+.09),(.02,z+.13)],M[pick('front','metal','sofa2')]); sph(x,y,z+.05,.04,M['lamp']); light('SPOT',x,y,z+.0,e,WARM,.05,spot=140)
    if kind=='globe': globe(x,y,z,.09,e*.5); cyl(x,y,z+.08,z+.13,.025,M['metal'])
    if kind=='drum': cyl(x,y,z,z+.20,.21,M['shade'],cap=False); light('POINT',x,y,z+.08,e*.7,WARM,.08); light('SPOT',x,y,z,e*.5,WARM,.1,spot=140)
def chand(x,y,z,r,n,e):
    cyl(x,y,H-.035,H,.07,M['metal']); rod((x,y,z),(x,y,H),.007,M['metal']); sph(x,y,z,.035,M['metal'])
    for i in range(n):
        a=2*math.pi*i/n+.3; p=(x+r*math.cos(a),y+r*math.sin(a)); rod((x,y,z),(*p,z+.02),.006,M['metal']); cyl(*p,z+.0,z+.05,.02,M['metal']); sph(*p,z+.10,.062,M['globe'])
    light('POINT',x,y,z+.12,e,WARM,.2); light('SPOT',x,y,z-.06,e*.5,WARM,.12,spot=150)
def ring(x,y,z,r,e):
    bm=bmesh.new(); n=72;k=12
    v=[[bm.verts.new((x+(r+.016*math.cos(2*math.pi*j/k))*math.cos(2*math.pi*i/n),y+(r+.016*math.cos(2*math.pi*j/k))*math.sin(2*math.pi*i/n),z+.016*math.sin(2*math.pi*j/k))) for j in range(k)] for i in range(n)]
    for i in range(n):
        for j in range(k): bm.faces.new((v[i][j],v[(i+1)%n][j],v[(i+1)%n][(j+1)%k],v[i][(j+1)%k]))
    emit(bm,M['lamp'],True); cyl(x,y,H-.03,H,.07,M['metal'])
    for i in range(3): a=2*math.pi*i/3; rod((x+r*math.cos(a),y+r*math.sin(a),z),(x,y,H-.02),.0015,M['metal'])
    light('AREA',x,y,z-.03,e,WARM,r*1.6)
def disc(x,y,r,e): cyl(x,y,H-.06,H,r,M['white'],bev=.015); cyl(x,y,H-.066,H-.03,r-.02,M['globe']); light('AREA',x,y,H-.08,e,WARM,r*1.5)
TX,TY=1.75,3.98    # dining table
if A: 
    ring(TX,TY,1.78,.42,26); B(1.0,6.60,H-.028,2.9,6.632,H-.0,M['black'],.002)
    for x in(1.3,1.8,2.3,2.7): cyl(x,6.616,H-.15,H-.03,.026,M['black']); light('SPOT',x,6.616,H-.16,9,WARM,.03,spot=60,aim=(x-.1,7.6,.4))
    ring(5.15,8.45,2.35,.30,16)
    for y in(.0,): pass
    pend(5.95,2.15,1.62,'dome',18); pend(6.33,2.15,1.62,'dome',18) if 0 else None
    disc(5.0,5.05,.23,18)
    B(0.03,2.4,H-.012,.05,8.2,H-.004,M['led'])
if BB: chand(TX,TY,2.02,.34,8,20); chand(1.75,7.0,2.30,.24,6,14); chand(5.15,8.35,2.28,.25,6,14); pend(6.05,2.15,1.75,'globe',16); disc(5.0,5.05,.24,18)
if C: pend(TX,TY,1.80,'drum',24); disc(1.75,7.0,.26,22); disc(5.15,8.3,.26,20); pend(6.05,2.15,1.65,'dome',18); disc(5.0,5.05,.24,18)
# ---------- furniture parts
def cab(x0,y0,x1,y1,z0,z1,n,side,m,rows=(1,),body='white',h=True,plinth=.08,gap=.003):  # front on side
    B(x0,y0,z0+plinth,x1,y1,z1,M[m] if not A else M[m]); 
    if plinth: 
        d=.05; B(x0+(d if side=='W' else 0),y0+(d if side=='N' else 0),z0,x1-(d if side=='E' else 0),y1-(d if side=='S' else 0),z0+plinth,M['black' if not BB else m])
    v=side in'EW'; a,b=(y0,y1) if v else (x0,x1); w=(b-a)/n; Z=z0+plinth; T=sum(rows)
    for i in range(n):
        z=Z
        for rr in rows:
            zz=z+(z1-Z)*rr/T; u0,u1=a+i*w+gap,a+(i+1)*w-gap; za,zb=z+gap,zz-gap; z=zz
            def P(ua,ub,zc,zd,t0,t1,mm,bev=.002):
                if side=='S': B(ua,y1+t0,zc,ub,y1+t1,zd,mm,bev)
                if side=='N': B(ua,y0-t0,zc,ub,y0-t1,zd,mm,bev)
                if side=='E': B(x1+t0,ua,zc,x1+t1,ub,zd,mm,bev)
                if side=='W': B(x0-t0,ua,zc,x0-t1,ub,zd,mm,bev)
            P(u0,u1,za,zb,0.001,.019,M[m])
            if BB:
                k=.055 if min(u1-u0,zb-za)>.2 else .025
                P(u0,u1,za,za+k,.019,.026,M[m]);P(u0,u1,zb-k,zb,.019,.026,M[m]);P(u0,u0+k,za,zb,.019,.026,M[m]);P(u1-k,u1,za,zb,.019,.026,M[m])
            if h and not A:
                left=i%2==1
                if zb-za>.5:
                    hu=u0+.035 if left else u1-.035; L=.16 if BB else .20; zc=1.05 if zb>1.6 and za<.9 else (za+.12+L/2 if za>1 else zb-.10-L/2)
                    P(hu-.005,hu+.005,zc-L/2,zc+L/2,.036,.046,M['metal']);P(hu-.004,hu+.004,zc-L/2+.01,zc-L/2+.02,.019,.04,M['metal']);P(hu-.004,hu+.004,zc+L/2-.02,zc+L/2-.01,.019,.04,M['metal'])
                else:
                    c=(u0+u1)/2; zc=(za+zb)/2; P(c-.07,c+.07,zc-.005,zc+.005,.036,.046,M['metal']);P(c-.06,c-.05,zc-.004,zc+.004,.019,.04,M['metal']);P(c+.05,c+.06,zc-.004,zc+.004,.019,.04,M['metal'])
def chair(x,y,r,s=1):
    with at(x,y,r):
        c=M['chair']
        if A:
            for sx in(-1,1):
                for sy in(-1,1): rod((sx*.20,sy*.19,0),(sx*.16,sy*.15,.42),.011,M['black'])
            cush(0,0,.455,.46,.45,.09,c,.5,.5); 
            with tilt(0,-.19,.47,-10+20): pass
            with tilt(0,-.20,.46,8): cush(0,0,.21,.45,.055,.36,c,.5,.4)
        elif BB:
            for sx in(-1,1):
                for sy in(-1,1): rod((sx*.20,sy*.20,0),(sx*.175,sy*.17,.40),.012,M['metal'])
            cush(0,.0,.44,.50,.48,.13,c,.5,.55); 
            for k in range(-3,4):
                a=k*.27; X=.225*math.sin(a)*1.15;Y=.02-.245*math.cos(a)
                with at(X,Y,math.degrees(-a)*-1 if 0 else math.degrees(a)*-1*-1 if 0 else math.degrees(a)): cush(0,0,.64,.085,.06,.44-.03*abs(k),c,.55,.6,24,16)
        else:
            w=M['wood']
            for sx in(-1,1):
                rod((sx*.19,.18,0),(sx*.17,.16,.43),.016,w); rod((sx*.19,-.20,0),(sx*.17,-.19,.84),.016,w)
            cush(0,0,.46,.44,.43,.07,c,.45,.4); cush(0,-.195,.75,.40,.045,.20,c,.45,.4)
def rug(x0,y0,x1,y1,rd=False):
    if A: B(x0,y0,.0,x1,y1,.016,M['rug'],.007)
    else: B(x0,y0,.0,x1,y1,.012,M['rug2'],.005); B(x0+.09,y0+.09,.0,x1-.09,y1-.09,.0135,M['rug'],.0); 
    if BB: 
        for k in(.16,.19): 
            for q in((x0+k,y0+k,x1-k,y0+k+.012),(x0+k,y1-k-.012,x1-k,y1-k),(x0+k,y0+k,x0+k+.012,y1-k),(x1-k-.012,y0+k,x1-k,y1-k)): B(q[0],q[1],0,q[2],q[3],.0142,M['rug2'])
def plant(x,y,h=1.2,pr=.15,n=17,seed=1):
    import random; q=random.Random(seed)
    lathe(x,y,[(.001,0),(pr*.75,0),(pr*.95,.04),(pr,pr*1.9),(pr*.92,pr*1.9),(pr*.9,pr*1.7)],M['pot']); cyl(x,y,pr*1.5,pr*1.72,pr*.9,M['soil'])
    z0=pr*1.7
    for i in range(n):
        a=q.uniform(0,6.28); t=q.uniform(.45,1); top=z0+(h-z0)*t; lean=(1.1-t)*.42*h*.6; tip=(x+lean*math.cos(a),y+lean*math.sin(a),top); rod((x+.02*math.cos(a),y+.02*math.sin(a),z0-.02),tip,.004,M['leaf'],6)
        L=q.uniform(.20,.32)*min(1,h/1.0); W_=L*.30; bm=bmesh.new(); N=9; pr_=None
        d=Vector((math.cos(a),math.sin(a),.35)).normalized(); sd=Vector((-math.sin(a),math.cos(a),0)); p=Vector(tip); cs=[]
        for k in range(N+1):
            u=k/N; w=W_*math.sin(math.pi*min(1,u**.75))**.8 if 0<u<1 else 0.002; d2=(d+Vector((0,0,-1.5*u))).normalized(); 
            cs.append((bm.verts.new(p+sd*w+Vector((0,0,w*.35))),bm.verts.new(p),bm.verts.new(p-sd*w+Vector((0,0,w*.35))))); p=p+d2*L/N
        for s,e in zip(cs,cs[1:]): bm.faces.new((s[0],s[1],e[1],e[0]));bm.faces.new((s[1],s[2],e[2],e[1]))
        emit(bm,M['leaf'],True)
def vase(x,y,z,s=1,m='pot',br=True):
    lathe(x,y,[(.001,z),(.045*s,z),(.07*s,z+.07*s),(.055*s,z+.16*s),(.025*s,z+.21*s),(.03*s,z+.24*s)],M[m])
    if br:
        import random;q=random.Random(int(x*100))
        for i in range(6):
            a=q.uniform(0,6.28);k=q.uniform(.05,.16)*s;t=(x+k*math.cos(a),y+k*math.sin(a),z+q.uniform(.42,.62)*s); rod((x,y,z+.2*s),t,.0018,M['wood'],5)
            for j in range(5): f=.55+j*.11; sph(x+(t[0]-x)*f+q.uniform(-.012,.012),y+(t[1]-y)*f+q.uniform(-.012,.012),z+.2*s+(t[2]-z-.2*s)*f,.011*s,M['pil2' if j%2 else 'throw'],1.5)
def books(x,y,z,n=5,along='x',flat=False):
    import random;q=random.Random(int(x*77+z*13)); p=0
    for i in range(n):
        m=M[q.choice(['pil1','pil2','throw','front','pil3','sofa2'])]
        if flat: B(x-.12+q.uniform(-.01,.01),y-.08,z+p,x+.12,y+.08,z+p+.028,m,.002);p+=.029
        else: w=q.uniform(.02,.04);h=q.uniform(.17,.25); B(x+p,y-.08,z,x+p+w,y+.07,z+h,m,.002);p+=w+.002
def art(side,pos,c,z,w,h,n):
    if n not in M: 
        m=mat(n,'#ffffff',.6); N=m.node_tree.nodes;L=m.node_tree.links; t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{HERE}/tex/{n}.jpg'); tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['UV'],t.inputs[0]); L.new(t.outputs[0],next(k for k in N if k.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    with at(*((c,pos) if side in'NS' else (pos,c)),{'N':0,'S':180,'W':270,'E':90}[side]):
        frame('N',.0,-w/2,w/2,z-h/2,z+h/2,.02,.03,'metal' if not C else 'wood')
        bm=bmesh.new(); uv=bm.loops.layers.uv.new(); f=bm.faces.new([bm.verts.new(p) for p in((-w/2+.01,.012,z-h/2+.01),(w/2-.01,.012,z-h/2+.01),(w/2-.01,.012,z+h/2-.01),(-w/2+.01,.012,z+h/2-.01))])
        for l,u in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[uv].uv=u
        emit(bm,M[n])
def tv(x,y,r,w,z):
    with at(x,y,r): B(-w/2,0,z,w/2,.035,z+w*.565,M['blackg'],.004)
col('furn')
FX=lambda n: col(n if EMPTY else 'furn')   # EMPTY=1: ta'mir tugagan, mebelsiz
# HALL
cab(.0,.02,.50,1.35,0,2.62,3,'E','front' if not C else 'white')
B(0,1.36,0,.42,2.02,.03,M['wood']);B(0,1.36,.40,.42,2.02,.45,M['wood'],.004); cush(.21,1.69,.49,.40,.63,.08,M['chair'],.4,.2)
B(0,1.36,.03,.02,2.02,2.62,M['front2' if not BB else 'front']);B(0,1.36,2.1,.42,2.02,2.62,M['front' if not C else 'white'],.003); 
for y in(1.5,1.69,1.88): rod((.02,y,1.72),(.08,y,1.74),.009,M['metal'])
cush(.12,1.52,1.35,.12,.24,.72,M['pil1'],.6,.5); B(.05,1.42,.04,.31,1.52,.12,M['black'],.03);B(.05,1.56,.04,.31,1.66,.12,M['black'],.03)
with at(1.62,1.05,90):
    if BB: cyl(0,0,0,.001,.001,M['metal']); frame('N',.0,-.33,.33,.55,2.05,.03,.03,'metal');B(-.32,.004,.56,.32,.01,2.04,M['mirror'])
    else: B(-.30,.004,.35,.30,.016,2.05,M['metal'],.003);B(-.29,.016,.36,.29,.019,2.04,M['mirror'])
B(.53,.05,0,1.48,.62,.012,M['rug2'],.004)
FX('fix')
# sliding glass partition (parked)
for z in(2.12,): B(.52,2.17,2.12,1.63,2.23,2.7,M['wall']);B(.52,2.17,2.09,1.63,2.23,2.12,M['metal'])
def slide(x0,x1,y):
    for q in((x0,x1,.01,.04),(x0,x1,2.05,2.09),(x0,x0+.03,.01,2.09),(x1-.03,x1,.01,2.09)): B(q[0],y-.012,q[2],q[1],y+.012,q[3],M['metal'])
    B(x0+.03,y-.003,.04,x1-.03,y+.003,2.05,M['glass'])
slide(.06,.66,2.215)
# BATH
def shower(x0,y0,x1,y1,wall):   # riser on `wall`
    cx,cy=(x0+x1)/2,(y0+y1)/2
    with at(*{'N':(cx,y0,0),'S':(cx,y1,180)}[wall]):
        rod((0,.05,1.0),(0,.05,2.15),.011,M['metal']);rod((0,.05,2.15),(0,.38,2.15),.011,M['metal']);cyl(0,.38,2.11,2.125,.13,M['metal']);B(-.14,.02,1.02,.14,.07,1.06,M['metal'],.01);rod((.09,.06,1.08),(.09,.1,1.55),.012,M['metal'])
        B(-.38,.0,1.28,-.12,.09,1.30,M['metal']);cyl(-.32,.045,1.30,1.45,.025,M['pil3']);cyl(-.24,.045,1.30,1.43,.025,M['white'])
        B(-.35,.012,.0,.35,.06,.004,M['steel'])
shower(1.78,.36,2.68,1.36,'N'); B(1.786,.366,0,2.68,1.36,.012,M['tilef'])
B(2.675,.36,.01,2.683,1.05,2.0,M['glass']);B(2.67,.36,2.0,2.688,1.36,2.02,M['metal']);B(1.78,1.352,.01,2.68,1.36,2.0,M['glass']);B(1.78,1.347,2.0,2.69,1.365,2.02,M['metal']);B(2.67,1.345,0,2.69,1.365,2.02,M['metal'])
cab(2.80,.008,3.50,.20,1.25,2.68,2,'S','front2' if not C else 'white',plinth=0); B(2.80,.008,0,3.50,.20,1.22,M['tilea']);B(2.80,.0,1.215,3.50,.215,1.25,M['top'],.003); EMPTY or vase(3.4,.11,1.25,.55); 
with at(3.13,.20): cush(0,.27,.33,.36,.54,.26,M['gloss'],.5,.6); cush(0,.28,.425,.37,.52,.045,M['gloss'],.35,.62); B(-.12,0,.96,.12,.012,1.12,M['metal'],.004)
cab(1.786,1.42,2.24,2.15,.32,.80,1,'E','front2',rows=(1,1),plinth=0); B(1.786,1.41,.80,2.26,2.16,.83,M['top'],.004)
cush(2.03,1.785,.895,.38,.48,.15,M['gloss'],.35,.5); cush(2.03,1.785,.955,.31,.41,.05,M['white'],.35,.5); rod((1.85,1.785,.83),(1.85,1.785,1.12),.014,M['metal']);rod((1.85,1.785,1.11),(1.98,1.785,1.10),.011,M['metal'])
if A: B(1.79,1.44,1.15,1.80,2.13,2.05,M['led']);B(1.80,1.42,1.13,1.81,2.15,2.07,M['mirror'])
elif BB:
    with at(1.79,1.785,270): 
        lathe(0,0,[(0,0)]*2,M['metal']) if 0 else None
        frame('N',0,-.31,.31,1.12,2.05,.025,.025,'metal');B(-.3,.004,1.13,.3,.012,2.04,M['mirror'])
    for y in(1.41,2.14): globe(1.87,y,1.62,.05,3)
else: B(1.79,1.44,1.15,1.81,2.13,1.95,M['mirror'],.002);B(1.79,1.5,1.99,1.86,2.07,2.02,M['lamp'])
light('AREA',2.0,1.78,2.1,5,WARM,.5); cyl(1.88,2.08,.83,.97,.025,M['pil3']); 
rod((3.49,1.45,1.15),(3.49,1.95,1.15),.008,M['metal']);B(3.455,1.5,.55,3.485,1.85,1.16,M['linen'],.012)
FX('furn')
# KITCHEN
kx0,kx1=3.666,6.12
F='front';F2=pick('front2','front','white')
cab(4.27,.006,kx1,.57,0,.86,4,'S','low')
cab(3.666,.62,4.25,1.55,0,.86,2,'E','low')
B(3.666,.006,.86,4.29,1.58,.90,M['top'],.004);B(4.27,.006,.86,kx1+.02,.61,.90,M['top'],.004)
B(3.666,.006,.90,kx1+.02,.016,1.45,M['splash']);B(3.666,.006,.90,3.676,1.58,1.45,M['splash'])
cab(3.666,.006,5.45,.34,1.45,2.18,4,'S',F2 if not BB else F,plinth=0);cab(3.666,.006,5.45,.34,2.18,2.69,4,'S',F,plinth=0,h=False)
cab(6.08,.006,6.70,.36,1.45,2.69,1,'S',F,plinth=0)  # boiler cabinet
cab(5.45,.006,6.08,.32,1.62,2.69,1,'S',F,plinth=0,h=False);B(5.47,.02,1.60,6.06,.34,1.625,M['black'],.003)
B(3.70,.05,1.437,5.40,.075,1.449,M['led']);light('AREA',4.55,.2,1.43,7,WARM,1.6,.05);light('AREA',5.77,.2,1.58,3,WARM,.4,.05)
if BB: B(3.666,.006,2.6,6.7,.38,2.70,M['front'],.01)
B(5.50,.07,.90,6.06,.55,.908,M['blackg'],.003); B(5.50,.592,.14,6.06,.612,.72,M['blackg'],.004);rod((5.56,.64,.66),(6.0,.64,.66),.008,M['metal'])
B(3.76,.74,.885,4.18,1.18,.9012,M['steel'],.004);B(3.79,.77,.80,4.15,1.15,.9014,M['black']);rod((3.73,.96,.90),(3.73,.96,1.22),.013,M['metal']);rod((3.73,.96,1.22),(3.95,.96,1.20),.011,M['metal']);rod((3.95,.96,1.20),(3.95,.96,1.14),.011,M['metal'])
# washer 
cab(3.666,1.60,4.27,2.21,0,2.69,1,'E',F if not C else F,rows=(.9,1.35,.45)) if not C else (B(3.68,1.62,.02,4.30,2.20,2.02,M['gloss'],.012),B(4.30,1.62,.70,4.302,2.20,.705,M['black']),rod((4.33,1.68,.8),(4.33,1.68,1.5),.009,M['steel']),cab(3.666,1.60,4.25,2.22,2.06,2.69,1,'E','white',plinth=0,h=False))
vase(4.45,.25,.90,.8);books(5.0,.2,.90,3,flat=True);cyl(5.25,.2,.90,1.06,.05,M['pot']);B(4.75,.03,.92,5.05,.05,1.22,M['wood'],.01);cyl(4.62,.33,.90,1.0,.04,M['white'])
tx,ty=6.10,2.15
if BB: 
    cyl(tx,ty,.72,.75,.45,M['top'],n=72,bev=.008);lathe(tx,ty,[(.25,0),(.24,.02),(.05,.06),(.035,.35),(.05,.68),(.15,.72)],M['metal'])
    CH=[(5.55,1.75,315),(5.55,2.55,225),(6.33,1.52,20),(6.33,2.78,160)]
else:
    B(5.55,1.80,.715,6.72,2.50,.75,M['wood'],.006)
    if A: 
        for x in(5.75,6.52): B(x-.03,1.95,0,x+.03,2.35,.715,M['wood'],.004)
    else:
        for x in(5.62,6.65):
            for y in(1.87,2.43): rod((x,y,0),(x,y,.715),.022,M['white'])
    CH=[(5.84,1.66,0),(6.40,1.66,0),(5.84,2.64,180),(6.40,2.64,180)]
for c in CH: chair(*c)
vase(6.12,2.15,.75,.75); cyl(5.9,2.2,.75,.79,.07,M['pot'],r2=.10)
plant(6.52,.24+.0,1.15,.13,seed=3) if 0 else None
# window dressing
def curtains(i,full=True):
    a,b,s,t=wins[i]; x=XE-.10
    if full:
        B(XE-.13,a-.42,H-.02,XE-.02,b+.42,H-.001,M['white']) if A else rod((x,a-.45,2.52),(x,b+.45,2.52),.012,M['metal'])
        zt=H-.02 if A else 2.5
        curt(a-.38,a+.06,x-.03,.02,zt,M['drape'],5,.034);curt(b-.06,b+.38,x-.03,.02,zt,M['drape'],5,.034,1);curt(a,b,x+.04,.03,zt,M['tulle'],14,.018)
    else:
        B(XE-.05,a-.04,t-.52,XE-.03,b+.04,t+.10,M['drape']);
        for k in range(3): cush(XE-.045,(a+b)/2,t-.53+k*.09,.04,b-a+.07,.085,M['drape'],.5,.1)
curtains(1,False); curtains(2,False); curtains(3)
# LIVING - dining
rug(.78,2.92,2.74,5.02)
if BB:
    B(TX-.80,TY-.45,.73,TX+.80,TY+.45,.765,M['top'],.012,3)
    for sx in(-1,1): lathe(TX+sx*.45,TY,[(.26,.0),(.25,.03),(.06,.08),(.05,.38),(.09,.62),(.2,.73)],M['wood'])
elif A:
    cush(TX,TY,.735,1.62,.92,.036,M['wood'],.12,.35,96,12)
    for sx in(-1,1): B(TX+sx*.45-.03,TY-.27,0,TX+sx*.45+.03,TY+.27,.72,M['wood'],.02)
else:
    B(TX-.76,TY-.45,.72,TX+.76,TY+.45,.75,M['wood'],.006)
    for sx in(-1,1):
        for sy in(-1,1): rod((TX+sx*.68,TY+sy*.38,0),(TX+sx*.66,TY+sy*.36,.72),.024,M['white'])
for x in(-.38,.38): chair(TX+x,TY-.60,0);chair(TX+x,TY+.60,180)
chair(TX-.98,TY,270);chair(TX+.98,TY,90)
vase(TX+.12,TY,.76,1.15);cyl(TX-.25,TY+.05,.76,.80,.08,M['pot'],r2=.13)
# column + shelves
L0,L1=.99,2.65
FX('fix'); colm=M[pick('acc' if not EMPTY else 'wall','wall','wall2')]; B(1.585,5.625,0,2.055,6.105,H-.001,colm); FX('furn')
for a,b in((L0,1.585),(2.055,L1)):
    w=M[pick('front2','front','white')]; B(a,5.70,0,b,6.09,.42,w,.003)
    xs=a if a<1.5 else b-.025; B(xs,5.70,0,xs+.025,6.09,H-.002 if not C else 2.1,w,.002)
    top=H if not C else 2.1
    for z in(.85,1.28,1.71,2.12 if not C else 2.08): B(a,5.70,z,b,6.09,z+.025,w,.002)
    if A: 
        for z in(.85,1.28,1.71,2.12): B(a+.03,5.72,z-.006,b-.03,5.735,z,M['led'])
    q=a+.08; books(q,5.88,.445,7);vase(q+.35,5.9,.875,.7,'pot',False);books(q,5.88,1.305,6);cyl(q+.2,5.88,1.735,1.86,.06,M['pil3']);books(q+.22,5.9,.445,2,flat=True)
B(L0,6.09,.18,L1,6.32,.42,M[pick('front2','front','front2')],.004) if 1 else None
if BB: B(L0-.01,6.09,.42,L1+.01,6.34,.445,M['top'],.004)
tv((L0+L1)/2,6.12,0,1.12,.78)
rug(.35,6.42,3.05,8.05)
# sofa corner : along S wall, chaise W
def sofa():
    c=M['sofa']; y1=8.24;x0=.03
    if A:
        B(x0,7.36,.10,2.34,y1,.27,c,.03,4);B(x0,6.72,.10,.93,7.38,.27,c,.03,4)
        cush(x0+.45,7.36,.35,.90,1.28,.19,c,.35,.16);cush(1.27,7.68,.35,.70,.64,.19,c,.35,.16);cush(1.95,7.68,.35,.68,.64,.19,c,.35,.16)
        B(x0,8.0,.10,2.34,y1,.66,c,.05,4);B(2.20,7.36,.10,2.38,y1,.55,c,.045,4);B(x0,6.72+.7,.1,x0+.16,y1,.6,c,.045,4)
        for x in(.55,1.27,1.93):
            with at(x,7.98,180,.42): 
                with tilt(0,0,0,12): cush(0,0,.18,.66,.20,.40,c,.55,.25)
    elif BB:
        B(x0,7.38,.14,2.36,y1,.30,c,.03,4)
        for i in range(3): cush(x0+.42+i*.66 if 0 else .50+i*.68,7.70,.38,.68,.68,.18,c,.4,.18)
        for i in range(9): cush(.27+i*.235,8.10,.56,.245,.20,.62,c,.6,.6,28,18)
        for x in(.12,2.27): cush(x,7.80,.44,.22,.86,.50,c,.4,.35);
        for x in(.15,2.24):
            for y in(7.45,8.18): cyl(x,y,0,.14,.014,M['metal'],r2=.02)
        # banquette ottoman
        cush(.42,6.98,.36,.62,.62,.20,M['sofa2'],.4,.35);
        for sx in(-1,1):
            for sy in(-1,1): rod((.42+sx*.24,6.98+sy*.24,0),(.42+sx*.22,6.98+sy*.22,.28),.012,M['metal'])
    else:
        B(x0,7.40,.08,2.32,y1,.28,c,.02,3);B(x0,6.80,.08,.85,7.42,.28,c,.02,3)
        cush(x0+.41,7.36,.36,.82,1.14,.18,c,.3,.14);cush(1.50,7.70,.36,1.30,.64,.18,c,.3,.12)
        B(x0,8.02,.08,2.32,y1,.70,c,.03,3);B(2.18,7.40,.08,2.34,y1,.56,c,.03,3)
        for x in(.55,1.25,1.88):
            with at(x,8.0,180,.43):
                with tilt(0,0,0,12): cush(0,0,.18,.62,.17,.38,c,.5,.25)
sofa()
def P2(x,y,z,s,m,yaw=0): pil(x,y,z,s,M[m],14 if 0 else 16,180+yaw)
P2(.32,7.74,.45,.46,'pil1',35);P2(.62,7.76,.45,.40,'pil2',12);P2(1.98,7.76,.45,.46,'pil3',-20);P2(1.70,7.72,.45,.38,'pil2',-8)
if not BB: 
    cush(.45,6.98,.46,.80,.36,.025,M['throw'],.3,.12)
if A: cyl(1.62,7.02,.0,.32,.36,M['top'],n=72,bev=.02);cyl(2.06,6.80,0,.42,.20,M['wood'],n=60,bev=.012)
elif BB:
    cyl(1.65,6.98,.38,.41,.42,M['top'],n=72,bev=.008)
    for i in range(3): a=2.1*i; rod((1.65+.3*math.cos(a),6.98+.3*math.sin(a),0),(1.65-.1*math.cos(a),6.98-.1*math.sin(a),.38),.012,M['metal'])
else:
    B(1.15,6.75,.36,2.05,7.22,.39,M['wood'],.006)
    for x in(1.22,1.98):
        for y in(6.82,7.15): rod((x,y,0),(x,y,.36),.016,M['white'])
zt=.33 if A else .41 if BB else .39
books(1.55,7.0,zt,2,flat=True);vase(1.78,7.02,zt,.6)
# floor lamp
if not C:
    lx,ly=3.24,7.62 if 0 else 7.9
    lx,ly=(2.5,7.95) if 0 else (.22,6.45)
    cyl(lx,ly,0,.02,.13,M['metal']);rod((lx,ly,0),(lx,ly,1.5),.009,M['metal']);cyl(lx,ly,1.42,1.68,.15,M['shade'],cap=False,r2=.13);light('POINT',lx,ly,1.55,7,WARM,.06)
plant(3.2,6.62 if 0 else 4.4+.0,.01,.01) if 0 else None
plant(.30,5.35,1.45,.16,20,seed=5)
if BB: art('S',8.25,.68,1.72,.52,.72,'art1');art('S',8.25,1.78,1.72,.52,.72,'art2')
elif LX: art('S',8.232,1.35,1.62,.95,.72,'art1')
elif C: art('S',8.262,.85,1.65,.46,.64,'art3');art('S',8.262,1.45,1.65,.46,.64,'art1')
else: art('S',8.262,1.35,1.62,.95,.72,'art1')
if A: art('W',.008,4.0,1.6,.75,1.0,'art2')
if BB:
    with at(.012,4.0,270): frame('N',0,-.55,.55,1.02,2.38,.035,.03,'metal');B(-.53,.006,1.03,.53,.014,2.37,M['mirror'])
if C: pass
# KIDS
rug(4.35,4.50,6.1,5.62)
def kbed(y0,y1,m,wallside):
    x0,x1=4.80,6.70; w=M[pick('wood','front','white')]
    B(x0,y0,.0 if not BB else .08,x1,y1,.30,w,.01);B(x1-.06,y0,0,x1,y1,.85 if not BB else .95,w if not BB else M['head'],.02)
    for i in range(2): B(x0+.05+i*.9,(y1 if wallside=='N' else y0-.006),.05,x0+.90+i*.9,(y1+.006 if wallside=='N' else y0),.26,M['front' if not C else 'white'],.002);
    c=(y0+y1)/2; cush((x0+x1)/2-.03,c,.38,x1-x0-.08,y1-y0-.04,.20,M['linen'],.3,.12)
    cush(5.42,c,.47,1.24,y1-y0+.02,.09,M[m],.35,.10);cush(6.12,c,.485,.18,y1-y0+.02,.07,M['linen'],.4,.12)
    cush(6.42,c,.55,.40,.62,.15,M['linen'],.7,.4);
    with at(6.33,c,90,.52): 
        with tilt(0,0,0,24): cush(0,0,.15,.34,.13,.30,M['kid2' if m=='kid1' else 'kid1'],.9,.4)
kbed(3.57,4.45,'kid1','N');kbed(5.65,6.53,'kid2','S')
B(6.24,4.47,.72,6.74,5.63,.75,M['wood'],.005);B(6.28,4.47,0,6.74,4.50,.72,M['white']);B(6.28,5.60,0,6.74,5.63,.72,M['white']);B(6.36,5.02,.45,6.72,5.08,.72,M['white'])
for y in(4.78,5.32):
    with at(6.03,y,270): 
        cyl(0,0,0,.02,.18,M['white']);cyl(0,0,.02,.42,.02,M['metal']);cush(0,0,.46,.38,.38,.07,M['kid1' if y<5 else 'kid2'],.5,.5);cush(0,-.17,.70,.34,.05,.24,M['kid1' if y<5 else 'kid2'],.5,.4)
for y in(4.56,5.55): cyl(6.62,y,.75,.765,.06,M['metal']);rod((6.62,y,.76),(6.55,y,1.08),.007,M['metal']);cyl(6.49,y,1.02,1.12,.055,M['metal'],r2=.03);light('SPOT',6.49,y,1.03,2.2,WARM,.03,spot=110)
cab(3.666,3.556,4.76,4.02,0,2.5,2,'S','front' if not C else 'white');cab(3.666,6.08,4.76,6.544,0,2.5,2,'N','front' if not C else 'white')
for y,s in((3.56,1),(6.54,-1)):
    B(4.95,y,1.45,6.2,y+s*.20,1.475,M['wood'],.003);
    with at(5.05,y+s*.1): books(0,0,1.475,8)
    sph(5.75,y+s*.1,1.55,.075,M['kid2']);cyl(5.98,y+s*.1,1.475,1.6,.045,M['kid1'])
# MASTER
rug(3.95,7.72,6.45,9.30)
bx=5.15
def bed():
    w=1.66; h=M['head']
    if A: 
        B(bx-w/2-.05,7.80,.10,bx+w/2+.05,9.80,.28,h,.03,3);B(bx-1.45,9.80,0,bx+1.50,9.86,1.05,M['acc'],.004);B(bx-w/2,9.70,.28,bx+w/2,9.80,.98,h,.04,3)
    elif BB:
        B(bx-w/2-.04,7.80,.10,bx+w/2+.04,9.78,.32,h,.03,3); n=9
        for i in range(n): cush(bx-w/2-.06+(i+.5)*(w+.12)/n,9.79,.78,(w+.12)/n+.012,.15,1.02,h,.6,.6,28,18)
        for x in(-1,1):
            for y in(7.9,9.6): cyl(bx+x*.78,y,0,.1,.02,M['metal'])
    else: B(bx-w/2-.03,7.82,.0,bx+w/2+.03,9.80,.30,h,.02,3);B(bx-w/2-.05,9.74,0,bx+w/2+.05,9.85,1.02,h,.03,3)
    cush(bx,8.78,.40,w,1.95,.24,M['linen'],.3,.1);cush(bx,8.40,.50,w+.08,1.22,.12,M['linen'],.35,.09);cush(bx,8.12,.525,w+.11,.56,.10,M['throw'],.35,.09);cush(bx,9.02,.535,w+.05,.26,.09,M['linen'],.45,.1)
    for x in(-.41,.41):
        with at(bx+x,9.62,180,.50): 
            with tilt(0,0,0,20): cush(0,0,.22,.70,.18,.46,M['linen'],.7,.35)
        with at(bx+x*.9,9.42,180,.50):
            with tilt(0,0,0,24): cush(0,0,.17,.48,.15,.38,M['pil1' if x<0 else 'pil3'],.8,.38)
bed()
for x in(4.02,6.27):
    if A: B(x-.22,9.42,.22,x+.22,9.80,.44,M['wood'],.006)
    elif BB: cyl(x,9.60,.50,.53,.21,M['top'],n=60,bev=.006);cyl(x,9.6,0,.02,.15,M['metal']);cyl(x,9.6,.02,.5,.018,M['metal'])
    else: cab(x-.21,9.44,x+.21,9.84,0,.48,1,'N','white',rows=(1,1))
    zz=.44 if A else .53 if BB else .48
    if A: rod((x,9.72,1.05),(x,9.72,H),.002,M['black']);cyl(x,9.72,.98,1.16,.03,M['black']);sph(x,9.72,.95,.05,M['globe']);light('POINT',x,9.66,.93,4,WARM,.05)
    else: lathe(x,9.62,[(.06,zz),(.065,zz+.02),(.03,zz+.06),(.055,zz+.16),(.015,zz+.24)],M['pot' if BB else 'metal']);cyl(x,9.62,zz+.24,zz+.42,.13,M['shade'],r2=.10,cap=False);light('POINT',x,9.62,zz+.33,4.5,WARM,.05)
    books(x,9.52,zz,2,flat=True) if A else None
B(3.70,6.71,.70,4.62,7.08,.74,M['wood' if not BB else 'front'],.006);B(3.70,6.71,.56,4.62,7.06,.70,M['front' if not C else 'white'],.004)
for x in(3.74,4.58): B(x-.015,6.74,0,x+.015,7.04,.56,M['metal' if BB else 'wood'],.003)
if BB: 
    with at(4.16,6.73): frame('N',0,-.26,.26,.92,1.85,.025,.02,'metal');B(-.25,.004,.93,.25,.01,1.84,M['mirror'])
else: cyl(4.16,6.72,0,0.001,.001,M['white']);B(3.92,6.712,.95,4.40,6.722,1.85,M['mirror'],.004)
cush(4.16,7.28,.42,.40,.40,.12,M['chair'],.4,.55);cyl(4.16,7.28,.02,.37,.13,M['metal'],r2=.16);vase(4.5,6.88,.74,.5);cyl(3.85,6.9,.74,.84,.025,M['pil3'])
B(4.72,6.71,.24,6.42,7.00,.46,M['front2' if not BB else 'front'],.004);tv(5.57,6.725,0,1.12,.95);books(4.95,6.86,.46,3,flat=True)
# DRESSING + SHOWER
W0,W1=.97,3.60; wm=M['front' if not C else 'white']; back=9.872
B(W0,9.86,0,W1,back,2.6,M['front2' if not BB else 'front']);B(W0,9.32,0,W1,back,.08,wm);B(W0,9.32,2.58,W1,back,2.62 if C else H-.002,wm)
xs=[W0,1.62,2.28,2.94,W1]
for i,x in enumerate(xs): B(min(x,W1-.025),9.32,.08,min(x,W1-.025)+.025,back,2.58,wm,.002)
import random;qq=random.Random(3)
for i in range(4):
    a,b=xs[i]+.025,xs[i+1]
    B(a,9.34,2.18,b,back,2.20,wm);B(a,9.36,2.172,b,9.375,2.18,M['led'])
    for k in range(2): B(a+.03+k*.3,9.45,2.20,a+.29+k*.3,9.82,2.42,M['sofa2' if k else 'pil2'],.02)
    if i in(0,2):
        rod((a,9.6,2.08),(b,9.6,2.08),.012,M['metal'])
        for k in range(9): u=a+.05+k*(b-a-.1)/8; cush(u,9.6,1.52 if i else 1.45,.045,.44,1.02 if i else 1.16,M[qq.choice(['pil1','pil2','throw','linen','pil3','sofa','drape'])],.5,.5,20,14)
        for z in(.10,.33): B(a+.003,9.325,z,b-.003,9.345,z+.21,M['front2' if not BB else 'front'],.003);B(a+.24,9.31,z+.16,b-.24,9.326,z+.17,M['metal'])
        B(a,9.33,.56,b,back,.585,wm)
    else:
        for z in(.72,1.05,1.40,1.78):
            B(a,9.34,z,b,back,z+.022,wm)
            for k in range(2):
                for s in range(3): B(a+.04+k*.30,9.42,z+.024+s*.05,a+.29+k*.30,9.76,z+.07+s*.05,M[qq.choice(['pil1','pil2','throw','linen','sofa'])],.018,3)
        for z in(.10,.40): B(a+.003,9.325,z,b-.003,9.345,z+.28,M['front2' if not BB else 'front'],.003);B(a+.24,9.31,z+.22,b-.24,9.326,z+.23,M['metal'])
FX('fix')
shower(.0,8.42,.92,9.87,'S'); B(.92,8.43,.01,.928,9.32,2.05,M['glass']);B(.915,8.43,2.05,.933,9.32,2.07,M['metal']);B(.915,8.83,0,.933,8.845,2.05,M['metal']);rod((.95,8.90,.95),(.95,8.90,1.25),.009,M['metal']);B(.90,9.30,0,.97,YE,H,M['tilew']);B(.90,8.42,0,.94,9.32,.02,M['metal'])
FX('furn')
rug(1.25,8.62,2.45,9.20)
if EMPTY: bpy.data.collections['furn'].hide_render=True
# ---------- world, sun
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.80,.90,1,1);bg.inputs[1].default_value=1.6
col('sun');s=light('SUN',0,0,5,2.6,(1,.93,.82),.02,aim=(-2.4,.9,3.1));s.data.angle=.03
# ---------- render
c=sc.cycles; sc.render.engine='CYCLES'; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=6;c.transparent_max_bounces=12;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.use_light_tree=True
sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=93
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam
V=dict( # cam, target, lens, hide-rule (axis,sign,plane), exposure, aspect
 sofa=((3.78,6.42,1.35),(.75,7.95,.85),18,[('x',1,3.465)],.45,.6667),
 tv=((3.30,8.22,1.40),(1.35,5.3,1.10),18,[('y',1,8.2)],.45,.6667),
 dining=((3.38,2.42,1.50),(1.15,5.0,1.02),17.5,[('y',-1,2.36)],.45,.6667),
 kitchen=((6.60,3.42,1.50),(4.45,.35,1.10),17.5,[('y',1,3.36)],pick(.05,-.05,.05),.6667),
 bed=((3.98,6.74,1.50),(5.62,9.45,.88),17.5,[('y',-1,7.01)],.4,.6667),
 kid=((3.42,5.12,1.50),(6.4,5.02,1.0),18,[('x',-1,3.69)],.35,.6667),
 bath=((3.22,2.42,1.50),(2.32,.5,1.05),16.5,[('y',1,2.16)],pick(.8,.55,.65),.6667),
 hall=((1.08,2.62,1.45),(.80,0,1.15),17,[('y',1,2.05)],.4,.6667),
 dress=((4.0,8.86,1.45),(.5,9.12,1.15),19,[('x',1,3.62)],.45,.6667),
 top=((3.38,10.9,14.2),(3.38,5.15,0),36,[],pick(-.15,-.1,-.15),1.18))
bpy.context.view_layer.update()
BX={}
for o in sc.objects:
    if o.type=='MESH':
        P=[v.co for v in o.data.vertices]; BX[o]=(min(p.x for p in P),max(p.x for p in P),min(-p.y for p in P),max(-p.y for p in P))
for v in views:
    p,t,ln,hide,ex,asp=V[v]
    for o,b in BX.items():
        o.visible_camera=not any((b[0]>=q if g>0 else b[1]<=q) if a=='x' else (b[2]>=q if g>0 else b[3]<=q) for a,g,q in hide)
    cam.location=(p[0],-p[1],p[2]); cam.rotation_euler=(Vector((t[0],-t[1],t[2]))-cam.location).to_track_quat('-Z','Y').to_euler()
    if v!='top':
        d=Vector((t[0]-p[0],-(t[1]-p[1]),0)); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cd.shift_y=(t[2]-p[2])/d.length*ln/36
    else: cd.shift_y=0
    cd.lens=ln;cd.clip_start=.06;cd.clip_end=100;sc.view_settings.exposure=ex-({'kitchen':.6,'kid':.25,'top':.1}.get(v,0) if EMPTY else 0)
    bpy.data.collections['ceil'].hide_render=v=='top'
    sc.render.resolution_x=Wd if v!='top' else int(Wd*.85);sc.render.resolution_y=int(sc.render.resolution_x*asp);sc.render.filepath=f'{HERE}/render/{OUT}{'x' if EMPTY else ''}_{v}.jpg'
    bpy.ops.render.render(write_still=True);print('DONE',OUT,v,flush=True)
