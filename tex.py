import os; os.makedirs('tex',exist_ok=True)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R=np.random.default_rng(4)
def noise(w,h,cx,cy,oct=4):
    o=np.zeros((h,w))
    for k in range(oct):
        a=R.random((max(2,cy*2**k),max(2,cx*2**k)))
        a=np.vstack([a,a[:1]]);a=np.hstack([a,a[:,:1]])
        i=np.array(Image.fromarray((a*255).astype('uint8')).resize((w+w//a.shape[1],h+h//a.shape[0]),3))[:h,:w]/255
        o+=(i-.5)/2**k
    return o
def save(a,n): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f'tex/{n}.jpg',quality=93)
def wood(w,h,base,dark,amt=.5):
    n=noise(w,h,3,50,4)+.55*noise(w,h,2,160,2)
    r=noise(w,h,2,7,3); ring=np.sin((np.linspace(0,1,h)[:,None]*26+r*7)*2)*.10
    t=np.clip(.45+n*amt+ring,0,1)[...,None]
    return np.array(base)*(1-t)+np.array(dark)*t
def planks(name,base,dark,rows=10,W=2048,H=2048):   # 2.4m x 1.9m
    out=np.zeros((H,W,3)); ph=H/rows
    for r in range(rows):
        y0,y1=int(r*ph),int((r+1)*ph); off=int((r*.37%1)*W)
        row=np.zeros((y1-y0,W,3))
        for k in range(2):
            p=wood(W//2,y1-y0,base,dark)*(1+R.uniform(-.09,.07)); p[:,:3]*=.55; row[:,k*W//2:(k+1)*W//2]=p
        row[:2]*=.55; out[y0:y1]=np.roll(row,off,1)
    save(out,name)
def herring(name,base,dark):
    # planks w x 4w, tile 8w x 8w
    u=128; N=u*8; big=np.zeros((N,N,3))
    for i in range(8):
        for j in range(-1,2):
            for ori in(0,1):
                p=wood(u*4,u,base,dark)*(1+R.uniform(-.13,.09)); p[:3]*=.5; p[:,:3]*=.5
                if ori==0: x,y=i*u+j*8*u,i*u
                else:
                    p=p.transpose(1,0,2); x,y=(i+4)*u-u*0+j*8*u,i*u-3*u-0
                ys=(np.arange(p.shape[0])+y)%N; xs=(np.arange(p.shape[1])+x)%N
                if ori==1: big[np.ix_(ys,xs)]=p
                else: big[np.ix_(ys,xs)]=p
    save(big,name)
def marble(name,base,vein,strength=.6,tile=True,W=2048,H=1024):
    n=noise(W,H,3,2,6); m=noise(W,H,5,3,6)
    v=np.exp(-np.abs(n)*34)*np.clip(.5+m*1.8,0,1)+.35*np.exp(-np.abs(m+.1)*60)
    c=noise(W,H,4,3,4)*.10
    a=np.array(base)*(1+c[...,None]); t=np.clip(v*strength,0,1)[...,None]
    a=a*(1-t)+np.array(vein)*t
    if tile: a[:3]*=.80;a[:,:3]*=.80
    save(a,name)
planks('oak_light',(.80,.70,.57),(.63,.52,.40)); planks('oak_lam',(.72,.61,.48),(.54,.43,.32),rows=9)
herring('herring',(.66,.53,.40),(.45,.33,.23))
save(wood(2048,1024,(.72,.60,.46),(.54,.42,.30)),'ven_oak'); save(wood(2048,1024,(.42,.29,.20),(.24,.155,.10)),'ven_walnut')
save(wood(2048,1024,(.79,.69,.56),(.66,.54,.41)),'ven_lite')
marble('marble',(.93,.915,.89),(.52,.48,.44),.62); marble('travert',(.80,.74,.66),(.64,.57,.49),.55)
marble('stone',(.70,.675,.64),(.60,.57,.53),.5); marble('slab',(.95,.94,.92),(.45,.42,.40),.75,False)
marble('concrete',(.80,.78,.75),(.73,.71,.68),.5)
def tile(name,col,g,nx,ny,W=1024,H=1024,stack=False,var=.05):
    im=np.ones((H,W,3))*np.array(g)
    for j in range(ny):
        for i in range(nx+1):
            o=0 if stack or j%2==0 else -.5
            x0,x1=int((i+o)*W/nx)+4,int((i+1+o)*W/nx)-4; y0,y1=int(j*H/ny)+4,int((j+1)*H/ny)-4
            im[y0:y1,max(0,x0):max(0,min(W,x1))]=np.array(col)*(1+R.uniform(-var,var))
    save(im,name)
tile('metro',(.93,.93,.90),(.78,.77,.74),4,8); tile('sage',(.50,.58,.50),(.75,.75,.70),12,3,stack=True,var=.10)
def cloth(name,c,amt=.06):
    a=np.array(c)*(1+ (noise(1024,1024,300,14,2)*amt+noise(1024,1024,14,300,2)*amt)[...,None]); save(a,name)
cloth('wp_sand',(.86,.82,.75)); cloth('wp_warm',(.88,.86,.81)); cloth('wp_dust',(.70,.755,.76))
def deco(name,bg,ln):      # fan / scallop wallpaper
    S=4;W=512*S;im=Image.new('RGB',(W,W),bg);d=ImageDraw.Draw(im);r=W//4
    for row in range(-1,10):
        y=row*r//2
        for k in range(-1,6):
            cx=k*r*2*0+k*r+(r//2 if row%2 else 0)
            q=r//2
            d.ellipse([cx-q,y,cx+q,y+2*q],fill=bg)
            for f in(1,.78,.56,.34): d.arc([cx-q*f,y+q-q*f,cx+q*f,y+q+q*f],180,360,fill=ln,width=S*2)
    im.resize((1024,1024),3).save(f'tex/{name}.jpg',quality=94)
deco('wp_fan',(178,190,180),(240,234,214))
def leaves(name,bg,cols):
    W=2048;im=Image.new('RGB',(W,W),bg)
    import math
    for n in range(38):
        x,y=R.random(2)*W; a=R.uniform(-.5,.5)-math.pi/2; c=cols[n%len(cols)]; L=R.uniform(260,430)
        for ox in(-W,0,W):
            for oy in(-W,0,W):
                d=ImageDraw.Draw(im); X,Y=x+ox,y+oy; pts=[]
                for k in range(15):
                    t=k/14; ang=a+t*.5; X+=math.cos(ang)*L/14;Y+=math.sin(ang)*L/14;pts.append((X,Y))
                    if k>1:
                        for s in(-1,1):
                            b=ang+s*.95; l=L*.22*(1-t*.65); w=l*.30
                            tip=(X+math.cos(b)*l,Y+math.sin(b)*l); m=(X+math.cos(b)*l*.5,Y+math.sin(b)*l*.5); nx,ny=-math.sin(b)*w,math.cos(b)*w
                            d.polygon([(X,Y),(m[0]+nx,m[1]+ny),tip,(m[0]-nx,m[1]-ny)],fill=c)
                d.line(pts,fill=c,width=5)
    im.resize((1024,1024),3).save(f'tex/{name}.jpg',quality=94)
leaves('wp_leaf',(222,214,198),[(196,192,170),(176,182,160),(206,198,178),(158,168,146)])
def kids(name,bg):
    W=2048;im=Image.new('RGB',(W,W),bg);d=ImageDraw.Draw(im)
    for r,(h,c) in enumerate([(700,(205,214,214)),(1050,(180,196,198)),(1400,(150,172,176)),(1720,(120,146,152))]):
        k=[1,2,3,2][r];pts=[(x,h+110*np.sin(2*np.pi*k*x/W+r*1.7)+60*np.sin(4*np.pi*k*x/W+r)) for x in range(0,W+8,8)]
        d.polygon(pts+[(W,W),(0,W)],fill=c)
    im.resize((1024,1024),3).save(f'tex/{name}.jpg',quality=94)
kids('mural',(236,232,222))
def art(name,bg,cs,seed):
    r=np.random.default_rng(seed);im=Image.new('RGB',(600,800),bg);d=ImageDraw.Draw(im)
    for c in cs:
        x,y,w=r.uniform(120,480),r.uniform(180,620),r.uniform(110,230); d.ellipse([x-w,y-w*r.uniform(.6,1.3),x+w,y+w],fill=c)
    d.arc([120,200,520,700],160,350,fill=(60,55,50),width=6);im.filter(ImageFilter.GaussianBlur(1)).save(f'tex/{name}.jpg')
art('art1',(236,230,220),[(196,170,140),(120,110,98),(214,198,176)],3);art('art2',(232,228,220),[(88,104,104),(190,164,130),(216,206,190)],8)
art('art3',(234,230,218),[(150,164,142),(200,176,146),(110,124,108)],5)
