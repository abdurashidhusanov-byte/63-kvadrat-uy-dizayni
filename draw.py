import json,math
INK='#1c2529';XE,YE=6.76,9.88
s2=lambda v:f'{v*100:.1f}'.rstrip('0').rstrip('.')
class D:
    def __init__(s,title): s.o=[];s.t=title
    def r(s,x0,y0,x1,y1,f='none',st=INK,w=1,x=''): s.o.append(f'<rect x="{s2(min(x0,x1))}" y="{s2(min(y0,y1))}" width="{s2(abs(x1-x0))}" height="{s2(abs(y1-y0))}" fill="{f}" stroke="{st}" stroke-width="{w}" {x}/>')
    def l(s,*p,st=INK,w=1,x=''): s.o.append(f'<polyline points="{" ".join(s2(a)+","+s2(b) for a,b in p)}" fill="none" stroke="{st}" stroke-width="{w}" {x}/>')
    def c(s,x,y,r,f='none',st=INK,w=1,x_=''): s.o.append(f'<circle cx="{s2(x)}" cy="{s2(y)}" r="{s2(r)}" fill="{f}" stroke="{st}" stroke-width="{w}" {x_}/>')
    def tx(s,x,y,t,z=15,f=INK,a='middle',b=400,rot=0,bg=None):
        t=str(t).replace('&','&amp;').replace('<','&lt;')
        ro=f' transform="rotate({rot} {s2(x)} {s2(y)})"' if rot else ''
        h=f' paint-order="stroke" stroke="{bg}" stroke-width="6" stroke-linejoin="round"' if bg else ''
        s.o.append(f'<text x="{s2(x)}" y="{s2(y)}" font-size="{z}" fill="{f}" text-anchor="{a}" font-weight="{b}"{ro}{h}>{t}</text>')
    def dim(s,x0,y0,x1,y1,t=None,off=0,z=14):
        v=abs(x1-x0)<.001; t=t or f'{round(abs(y1-y0 if v else x1-x0)*1000)}'
        s.l((x0,y0),(x1,y1),w=.9)
        for x,y in((x0,y0),(x1,y1)): s.l((x-.05,y+.05),(x+.05,y-.05),w=1.8)
        if v: s.tx(x0-.05,(y0+y1)/2,t,z,rot=-90,bg='#fff')
        else: s.tx((x0+x1)/2,y0-.05,t,z,bg='#fff')
    def save(s,n,vb=(-45,-130,780,1210)): 
        open(f'svg/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" role="img" aria-label="{s.t}" font-family="Golos Text,Arial,sans-serif">'+f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#fff"/>'+''.join(s.o)+'</svg>')
WIN=[(.40,1.22),(1.91,2.74),(3.80,5.30),(7.62,9.10)]
ROOM=dict(hall=(0,0,1.63,2.33,'Koridor'),bath=(1.78,0,3.51,2.18,'Vanna'),kit=(3.66,0,XE,3.40,'Oshxona'),kid=(3.66,3.55,XE,6.55,'Bolalar xonasi'),liv=(0,2.33,3.51,8.27,'Hol'),bed=(3.66,6.70,XE,YE,'Yotoqxona'),dress=(0,8.42,3.66,YE,'Garderob + dush'))
def ar(k):
    a,b,c,d,_=ROOM[k];v=(c-a)*(d-b); return v-{'hall':.52*.30,'bath':1.01*.36,'liv':.46*.47}.get(k,0)
def base(d,furn=True,fade=False):
    W=INK if not fade else '#4a5358'
    # walls
    def w(x0,y0,x1,y1,o=False): d.r(x0,y0,x1,y1,W if not o else '#4a5358',W,.6)
    O=.28
    w(-O,-O,0,YE+.42,1);w(-O,-O,.52,0,1);w(1.49,-O,XE+.42,0,1);w(-O,YE,XE+.42,YE+.42,1)
    y=-O
    for a,b in WIN: w(XE,y,XE+.42,a,1); y=b
    w(XE,y,XE+.42,YE+.42,1)
    w(3.51,0,3.66,2.44);w(3.51,3.29,3.66,5.09);w(3.51,5.94,3.66,8.42);w(1.63,0,1.78,2.33);w(1.78,2.18,2.62,2.33);w(3.42,2.18,3.51,2.33)
    w(3.66,3.40,XE,3.55);w(3.66,6.55,XE,6.70);w(0,8.27,2.56,8.42);w(3.41,8.27,3.66,8.42);w(0,2.03,.52,2.33);w(1.59,5.63,2.05,6.10);w(1.78,0,2.79,.36)
    for a,b in WIN:
        d.r(XE,a,XE+.42,b,'#fff',W,.8);d.r(XE+.22,a,XE+.30,b,'#dfeaf0','#5b88a5',1)
    st='#7d868a'
    # doors
    def door(hx,hy,w,a0,a1):
        import math as m
        x1,y1=hx+w*m.cos(m.radians(a0)),hy+w*m.sin(m.radians(a0));x2,y2=hx+w*m.cos(m.radians(a1)),hy+w*m.sin(m.radians(a1))
        sw=1 if a1>a0 else 0
        d.l((hx,hy),(x1,y1),st=st,w=2.2); d.o.append(f'<path d="M{s2(x1)} {s2(y1)}A{s2(w)} {s2(w)} 0 0 {sw} {s2(x2)} {s2(y2)}" fill="none" stroke="{st}" stroke-width=".8"/>')
    door(1.49,-.28,.97,-90,-180);door(3.42,2.18,.80,-90,-180);door(3.66,3.29,.85,0,-90);door(3.66,5.94,.85,0,-90);door(3.41,8.42,.85,90,180)
    d.r(.06,2.20,.66,2.23,'#5b88a5','#5b88a5',.5);d.l((.66,2.215),(1.60,2.215),st='#5b88a5',w=.8,x='stroke-dasharray="5 4"')
    if furn: furniture(d,'#a08d7c' if not fade else '#cfc8c0')
def furniture(d,c):
    R=lambda *a,f='none':d.r(*a,f,c,1)
    def ch(x,y): R(x-.22,y-.22,x+.22,y+.22)
    R(0,.02,.5,1.36);R(0,1.36,.42,2.02)
    for i in range(1,3): d.l((0,.02+i*.447),(.5,.02+i*.447),st=c)
    R(1.78,.36,2.68,1.36);d.l((1.78,.36),(2.68,1.36),st=c,w=.6);d.l((2.68,.36),(1.78,1.36),st=c,w=.6);R(1.78,1.42,2.26,2.15);d.o.append(f'<ellipse cx="313" cy="60" rx="18" ry="27" fill="none" stroke="{c}"/>');R(2.79,0,3.51,.20);d.o.append(f'<ellipse cx="203" cy="178" rx="15" ry="23" fill="none" stroke="{c}"/>')
    R(3.66,0,6.12,.6);R(3.66,.6,4.26,1.58);R(3.66,1.6,4.27,2.21);d.l((3.66,1.6),(4.27,2.21),st=c,w=.6);R(3.76,.74,4.18,1.18);R(5.47,.05,6.08,.55)
    for x in(5.62,5.92):
        for y in(.19,.41): d.c(x,y,.075,st=c)
    R(6.12,0,6.72,.36);R(5.55,1.80,6.72,2.50)
    for x in(5.84,6.40): ch(x,1.6);ch(x,2.7)
    R(3.66,3.55,4.76,4.03);R(3.66,6.07,4.76,6.55);R(4.80,3.57,6.72,4.45);R(4.80,5.65,6.72,6.53);R(6.24,4.47,6.74,5.63);ch(6.03,4.78);ch(6.03,5.32)
    for y in(3.7,5.78): R(6.25,y,6.62,y+.62)
    d.r(.95,3.53,2.55,4.43,'none',c,1,'rx="14"')
    for x in(1.37,2.13): ch(x,3.36);ch(x,4.6)
    ch(.75,3.98);ch(2.75,3.98)
    R(.99,5.70,1.59,6.09);R(2.05,5.70,2.65,6.09);R(.99,6.09,2.65,6.32)
    d.l((.03,8.24),(2.38,8.24),(2.38,7.36),(.93,7.36),(.93,6.75),(.03,6.75),(.03,8.24),st=c);d.l((.03,8.0),(2.2,8.0),(2.2,7.36),st=c,w=.7);d.c(1.62,7.02,.32,st=c)
    R(4.30,7.80,5.99,9.80);R(3.80,9.42,4.24,9.80);R(6.05,9.42,6.49,9.80);R(4.42,9.3,5.1,9.72);R(5.2,9.3,5.88,9.72);R(3.70,6.71,4.62,7.08);d.c(4.16,7.28,.2,st=c);R(4.72,6.71,6.42,7.0)
    R(0,8.42,.92,YE);d.l((0,8.42),(.92,YE),st=c,w=.6);d.l((.92,8.42),(0,YE),st=c,w=.6);R(.97,9.32,3.60,9.87);d.l((.97,9.6),(3.6,9.6),st=c,w=.6)
    for x in(1.62,2.28,2.94): d.l((x,9.32),(x,9.87),st=c)
def lab(d,k,x,y,z=18,area=True):
    d.tx(x,y,ROOM[k][4],z,b=600,bg='#fff')
    if area: d.tx(x,y+.23,f'{ar(k):.1f} m²'.replace('.',','),z-1,bg='#fff')
P1=dict(hall=(1.06,1.35),bath=(3.0,1.48),kit=(4.95,2.85),kid=(5.2,5.0),liv=(2.92,4.98),bed=(5.15,8.6),dress=(1.72,8.68))
# 1 dimensions
d=D("O'lchamlar chizmasi");base(d)
for k,p in P1.items(): lab(d,k,*p)
d.dim(-.28,-.80,XE+.42,-.80);d.dim(0,-.52,1.63,-.52);d.dim(1.78,-.52,3.51,-.52);d.dim(3.66,-.52,XE,-.52)
d.dim(-.52,0,-.52,2.33);d.dim(-.52,2.33,-.52,8.27);d.dim(-.52,8.42,-.52,YE)
X=7.42;p=0
for a,b in((0,3.40),(3.55,6.55),(6.70,YE)): d.dim(X,a,X,b)
X=7.78
for a,b in WIN: d.dim(X,a,X,b)
X=8.12;d.dim(X,-.28,X,YE+.42)
d.dim(0,2.62,3.51,2.62);d.dim(.95,9.24,3.66,9.24);d.dim(0,9.1,.92,9.1,z=12);d.dim(3.38,2.4,3.38,5.6) if 0 else None
d.dim(0,5.52,1.59,5.52,z=12);d.dim(2.05,5.52,3.51,5.52,z=12);d.dim(1.78,1.98+.0,3.51,1.98,z=12) if 0 else None
d.dim(3.20,6.10,3.20,8.27,z=12)
d.tx(3.38,10.65,"O'lchamlar mm da, shift balandligi 2,70 m deb olingan",15)
d.save('olcham',(-85,-130,940,1210))
# 2 warm floor
HOT='#d9481c'
d=D("Issiq pol konturlari");LO=[]
def loop(n,k,rects,step,feed,col):
    A=sum((c-a)*(b_-b) for a,b,c,b_ in rects)
    for a,b,c,e in rects:
        d.r(a,b,c,e,'#fdeee6','none',0)
    for a,b,c,e in rects:
        a+=.07;b+=.07;c-=.07;e-=.07;w=max(1,round((c-a)/step));pts=[];hor=(c-a)<(e-b)
        if hor:
            m=max(1,round((e-b)/step))
            for i in range(m+1): y=b+(e-b)*i/m; pts+= [(a,y),(c,y)] if i%2==0 else [(c,y),(a,y)]
        else:
            for i in range(w+1): x=a+(c-a)*i/w; pts+= [(x,b),(x,e)] if i%2==0 else [(x,e),(x,b)]
        d.l(*pts,st=col,w=2.2,x='stroke-linejoin="round"')
    LO.append(dict(n=n,name=k,area=round(A,1),step=int(step*100),len=round(A/step+feed)))
Cc=['#d9481c','#b3361a','#e07a2f','#c4392b','#e39a3b','#a8442f']
loop('K1','Koridor',[(.56,.04,1.6,2.0)],.15,2,Cc[0])
loop('K2','Vanna',[(1.80,.38,2.66,1.36),(2.70,.95,3.49,2.15)],.10,5,Cc[1])
loop('K3','Oshxona',[(4.32,.66,6.70,3.36),(3.70,2.26,4.32,3.36)],.15,10,Cc[2])
loop('K4','Hol, ovqatlanish qismi',[(.06,2.42,3.45,5.56)],.15,3,Cc[3])
loop('K5','Hol, divan qismi',[(1.0,6.38,3.45,7.30),(2.44,7.30,3.45,8.22),(.06,5.64,.95,6.70),(2.70,5.64,3.45,6.38)],.15,12,Cc[4])
loop('K6','Garderob va dush',[(.96,8.46,3.60,9.28),(.04,8.46,.88,9.84)],.12,18,Cc[5])
base(d,True,True)
d.r(.02,1.40,.42,1.98,'#fff',HOT,3);d.tx(.22,1.76,'KL',17,HOT,b=700)
for n,x,y in(('K1',1.08,1.05),('K2',3.08,1.62),('K3',5.0,1.55),('K4',1.75,4.05),('K5',2.45,6.85),('K6',2.2,8.95)):
    d.c(x,y,.21,'#fff',HOT,2.5);d.tx(x,y+.06,n,17,HOT,b=700)
for a,b in WIN[2:]:
    c=(a+b)/2;d.r(6.62,c-.5,6.74,c+.5,'#2f6f9f','#2f6f9f',1)
d.tx(5.55,5.12,'Radiator',15,'#2f6f9f',b=600,bg='#fff');d.tx(5.55,5.32,'pol isitilmaydi',14,'#2f6f9f',bg='#fff');d.tx(5.15,8.55,'Radiator',15,'#2f6f9f',b=600,bg='#fff');d.tx(5.15,8.75,'pol isitilmaydi',14,'#2f6f9f',bg='#fff')
d.r(6.2,.03,6.65,.33,'#fff',HOT,2.5);d.tx(6.42,.24,'Kotyol',13,HOT,b=700)
d.tx(3.38,10.65,"KL: kollektor shkafi. Mebel ostiga quvur yotqizilmaydi",15)
d.save('issiq_pol')
# 3 water
d=D("Suv va kanalizatsiya");base(d,True,True);HW,CW,SW='#cf3d2b','#2673b8','#6a4b2f'
def pt(x,y,n,c=INK): d.c(x,y,.13,'#fff',c,2.5);d.tx(x,y+.05,n,15,c,b=700)
d.l((2.05,.30),(2.05,.70),st=SW,w=7);d.l((2.05,.30),(3.13,.30),st=SW,w=10);d.l((1.90,.30),(1.90,1.78),st=SW,w=5);d.l((2.05,.22),(3.58,.22),(3.58,.96),(3.85,.96),st=SW,w=5);d.l((3.58,.45),(5.15,.45),st=SW,w=4)
d.l((.46,9.45),(.12,9.45),(.12,2.18),(1.70,2.18),(1.70,.30),(1.9,.30),st=SW,w=5,x='stroke-dasharray="14 9"')
d.l((6.42,.15),(2.35,.15),(2.35,.55),st=HW,w=2.4);d.l((2.35,.15),(1.84,.15),(1.84,1.65),(1.95,1.65),st=HW,w=2.4);d.l((3.95,.15),(3.95,.85),st=HW,w=2.4);d.l((.22,9.72),(.22,2.40),(1.55,2.40),(1.55,.15),(1.84,.15),st=HW,w=2.4)
d.l((6.36,.08),(2.45,.08),(2.45,.55),st=CW,w=2.4);d.l((2.45,.08),(1.80,.08),(1.80,1.90),(1.95,1.90),st=CW,w=2.4);d.l((4.05,.08),(4.05,.85),st=CW,w=2.4);d.l((2.95,.08),(2.95,.35),st=CW,w=2.4);d.l((5.1,.08),(5.1,.40),st=CW,w=2.4);d.l((.32,9.72),(.32,2.50),(1.60,2.50),(1.60,.08),(1.80,.08),st=CW,w=2.4)
d.c(2.0,.2,.15,SW,SW,1);d.tx(2.0,.25,'ST',14,'#fff',b=700)
for x,y,n in((2.4,.86,1),(3.13,.62,2),(2.05,1.78,3),(3.97,.98,4),(4.55,.30,5),(5.15,.30,6),(6.42,.18,7),(.46,9.15,8)): pt(x,y,n)
d.tx(1.75,5.0,'Kanalizatsiya Ø50, taxminan 11 m',16,SW,b=600,bg='#fff');d.tx(1.75,5.24,"nishab uchun 33 sm kerak",16,SW,bg='#fff')
for i,(c,t) in enumerate(((HW,'issiq suv Ø20'),(CW,'sovuq suv Ø20'),(SW,'kanalizatsiya Ø50 va Ø110'))):
    x=(.1,2.2,4.3)[i];d.l((x,10.6),(x+.35,10.6),st=c,w=5);d.tx(x+.42,10.65,t,15,a='start')
d.save('suv')
# 4 light
SP=dict(hall=[(1.05,.55),(1.05,1.35),(1.05,2.1)],bath=[(2.23,.85),(3.12,.85),(2.23,1.75),(3.12,1.65)],kit=[(4.55,.95),(5.45,.95),(6.3,.95),(4.55,2.6)],
 liv=[(.45,2.9),(3.05,2.9),(.45,3.95),(3.05,3.95),(.45,5.05),(3.05,5.05),(.45,6.45),(3.05,6.45),(.45,7.8),(1.75,7.95),(3.05,7.8)],kid=[(4.15,4.35),(4.15,5.05),(4.15,5.75),(6.3,5.05)],bed=[(4.0,7.15),(5.2,7.05),(6.35,7.15)],dress=[(.45,8.95),(1.45,8.87),(2.35,8.87),(3.2,8.87)])
G='#b87900'
d=D("Yoritish chizmasi");base(d,True,True)
for r,l in SP.items():
    for x,y in l: d.c(x,y,.075,'#ffd466',G,2)
def big(x,y,n,r=.24): d.c(x,y,r,'#ffe9b0',G,2.5);d.l((x-r,y),(x+r,y),st=G,w=1);d.l((x,y-r),(x,y+r),st=G,w=1);d.tx(x,y-r-.08,n,16,G,b=700,bg='#fff')
big(1.75,3.98,'L1',.34);big(1.75,7.0,'L2');big(6.1,2.15,'L3',.18);big(5.0,5.05,'L4');big(5.15,8.40,'L5')
LED='#e0483a'
for p in(((3.70,.38),(5.42,.38)),((1.0,9.28),(3.58,9.28)),((1.72+.1,1.45),(1.82,2.12))): d.l(*p,st=LED,w=4,x='stroke-dasharray="9 5"')
for x,y in((4.02,9.70),(6.27,9.70),(6.62,4.56),(6.62,5.55)): d.o.append(f'<path d="M{s2(x-.09)} {s2(y+.08)}L{s2(x+.09)} {s2(y+.08)}L{s2(x)} {s2(y-.09)}Z" fill="#ffd466" stroke="{G}" stroke-width="2"/>')
SWs=[(1.56,.22,'1'),(2.52,2.43,'2'),(3.41,2.34,'3'),(3.41,5.0,'4'),(2.46,8.17,'5'),(3.76,8.2,'6'),(4.0,9.25,'7'),(6.27,9.25,'7'),(.62,2.44,'1')]
for x,y,n in SWs: d.r(x-.1,y-.1,x+.1,y+.1,INK,INK,1);d.tx(x,y+.055,n,15,'#fff',b=700)
d.c(.2,10.6,.075,'#ffd466',G,2);d.tx(.34,10.65,'spot',15,a='start');d.r(1.0,10.5,1.2,10.7,INK);d.tx(1.28,10.65,'viklyuchatel',15,a='start');d.l((2.75,10.6),(3.15,10.6),st=LED,w=4,x='stroke-dasharray="9 5"');d.tx(3.22,10.65,'LED lenta',15,a='start');d.o.append(f'<path d="M451 1068L469 1068L460 1051Z" fill="#ffd466" stroke="{G}" stroke-width="2"/>');d.tx(4.75,10.65,'bra yoki stol lampasi',15,a='start')
d.save('svet')
# 5 sockets
d=D("Rozetkalar chizmasi");base(d,True,True);E='#3b3fae'
SO=[(.12,1.42,1),(3.42,1.42,1),(1.88,2.08,1),(4.45,.12,2),(4.95,.12,2),(5.35,.5,1),(4.85,.5,1),(5.78,.5,'16'),(3.80,1.9,1),(6.60,.25,1),(6.62,2.62,2),
 (.12,3.0,1),(3.40,4.55,1),(.12,5.0,1),(1.82,6.2,4),(2.5,6.0,1),(.12,6.62,2),(2.48,8.12,2),
 (6.62,4.63,2),(6.62,5.47,2),(4.90,3.66,1),(4.90,6.44,1),(4.0,9.75,2),(6.27,9.75,2),(5.57,6.82,4),(4.5,6.82,2),(3.76,8.05,1),(3.45,9.75,1)]
tot=0
for x,y,n in SO:
    k=n if isinstance(n,int) else 1;tot+=k;d.c(x,y,.115,'#fff',E,2.4);d.tx(x,y+.05,n,14,E,b=700)
d.r(.02,.05,.42,.35,'#fff',E,3);d.tx(.22,.25,'Shit',15,E,b=700)
d.r(.62,2.62-.12,.88,2.62+.02,'none','none')
d.tx(3.38,10.65,f'Doiradagi son: shu nuqtadagi rozetkalar soni. 16: pech uchun alohida liniya',15)
d.save('rozetka')
per=sum(2*((ROOM[k][2]-ROOM[k][0])+(ROOM[k][3]-ROOM[k][1])) for k in('hall','liv','kid','bed'))
json.dump(dict(area={k:round(ar(k),1) for k in ROOM},tot=round(sum(ar(k) for k in ROOM),1),loops=LO,pipe=sum(l['len'] for l in LO),warm=round(sum(l['area'] for l in LO),1),spots={k:len(v) for k,v in SP.items()},nspot=sum(map(len,SP.values())),sock=tot,per=per),open('data.json','w'),ensure_ascii=False,indent=0);print(open('data.json').read())
w=[75600,231000,4537500,1850000,1824000,180000,2108000,6050000,1500000,1430000,3075000,924000,17680000];print('dev',sum(w),'san',sum([722400,693000,520000,154000,182000,5000000,2250000,850000,800000,2400000,850000,1700000,2835000]),'pol',314050+4082650+942150+3454550,11346000+8793400+41465100+18956400,80560900+3500000+805609+6444872)
