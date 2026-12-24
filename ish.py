# Premium uslub uchun ish chizmalari to'plami: ish.html (A3, 1:50 va 1:25). Raqamlar modeldan, joyida o'lchanmagan
import json,math,contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from draw import *
    from cost import Y,usd
import draw
ROOM['liv']=ROOM['liv'][:4]+('Zal',)
HOT,BLU,BRN,GRN,OR_,VIO='#cf3d2b','#2673b8','#6a4b2f','#1f7a4d','#b87900','#3b3fae'
e=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
RN=dict(hall='Koridor',bath='Vanna',kit='Oshxona',liv='Zal',kid='Bolalar',bed='Yotoqxona',dress='Garderob')
def out(d,mm=.2,vb=(-45,-130,780,1200)):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" style="width:{vb[2]*mm:.1f}mm;height:{vb[3]*mm:.1f}mm" font-family="Golos Text,Arial,sans-serif">'+''.join(d.o)+'</svg>'
# devor tomonlari: A yuqori, B o'ng, C past, D chap. off = devorga qarab turganda CHAP burchakdan masofa
def wpt(r,s,p):
    x0,y0,x1,y1,_=ROOM[r]; return dict(A=(p,y0),B=(x1,p),C=(p,y1),D=(x0,p))[s]
def off(r,s,p):
    x0,y0,x1,y1,_=ROOM[r]; return dict(A=p-x0,B=p-y0,C=x1-p,D=y1-p)[s]
ins=lambda s,k:dict(A=(0,k),B=(-k,0),C=(0,-k),D=(k,0))[s]
# rozetkalar: xona, devor, joy, balandlik sm, dona, izoh, liniya
SOK=[('hall','D',1.69,110,1,"ilgich yonida, telefon",'R1'),
('liv','D',3.0,30,1,"changyutgich",'R1'),('liv','D',5.62,30,2,"torsher, telefon",'R1'),('liv','B',4.55,30,1,"stol tomoni",'R1'),('liv','B',6.85,113,4,"televizor orqasi, yonida internet",'R1'),('liv','B',7.75,30,1,"zaxira",'R1'),('liv','C',2.30,30,2,"gul va zaryad",'R1'),
('dress','A',2.30,30,1,"changyutgich, dazmol",'R2'),('bed','D',8.05,30,1,"changyutgich",'R2'),('bed','A',4.50,90,2,"pardoz stoli",'R2'),('bed','A',5.57,125,4,"televizor orqasi, yonida internet",'R2'),('bed','C',4.02,65,2,"karavot chapi",'R2'),('bed','C',6.27,65,2,"karavot o'ngi",'R2'),
('kid','A',6.30,65,1,"karavot yoni",'R3'),('kid','B',5.42,90,4,"yozuv stoli",'R3'),('kid','C',6.30,65,1,"karavot yoni",'R3'),
('kit','A',4.45,110,2,"ish joyi",'R4'),('kit','A',5.05,110,2,"ish joyi",'R4'),('kit','A',5.77,200,1,"vityajka, shkaf ichida",'R4'),('kit','B',2.62,30,2,"stol yoni",'R4'),
('kit','D',1.90,30,1,"muzlatkich",'R5'),('kit','A',6.32,40,1,"kir mashina",'R6'),('kit','D',1.30,40,1,"idish yuvgich, rakovina shkafida",'R7'),('kit','A',6.18,40,1,"elektr pech",'R8'),('kit','A',6.60,170,1,"kotyol, shkaf ichida",'R9'),
('bath','D',2.08,100,1,"fen, IP44",'R10'),('bath','B',1.42,110,1,"sochiq quritgich, IP44",'R10')]
CAB=[('hall','D',1.0,60,"issiq pol nasosi, kollektor shkafi ichida",'R9'),('liv','B',8.0,235,"konditsioner uchun kabel uchi",'R11'),('bed','B',7.25,235,"konditsioner uchun kabel uchi",'R12'),('bath','D',1.785,200,"oyna yorug'ligi",'Y2'),('bath','A',2.35,235,"ventilyator, shaxta devorida",'Y2')]
SHIT=(.10,.22)
LINE=[('Y1','Yoritish: koridor, zal, garderob','3×1,5','C10','U1'),('Y2','Yoritish: qolgan xonalar','3×1,5','C10','U1'),('R5','Muzlatkich','3×2,5','C16','U1'),('R9','Kotyol va issiq pol nasosi','3×2,5','C10','U1'),
('R1','Zal va koridor rozetkalari','3×2,5','C16','U2'),('R2','Yotoqxona va garderob rozetkalari','3×2,5','C16','U2'),('R3','Bolalar xonasi rozetkalari','3×2,5','C16','U2'),
('R4','Oshxona ish joyi, vityajka, stol','3×2,5','C16','U3'),('R7','Idish yuvgich','3×2,5','C16','U3'),('R8','Elektr pech, 3,5 kVt gacha','3×2,5','C16','U3'),
('R6','Kir mashina','3×2,5','C16','U4'),('R10','Vanna rozetkalari','3×2,5','C16','U4'),('R11','Konditsioner, zal','3×2,5','C16','U4'),('R12','Konditsioner, yotoqxona','3×2,5','C16','U4')]
SPT={k:v for k,v in SP.items() if k in('hall','bath','liv','dress')}
LMP=[('L1',1.75,3.98,'liv',"halqa lyustra, 85 sm, stoldan 100 sm balandda"),('L2',1.516,6.95,'liv',"trek 2 m, 4 chiroq reykaga qaratilgan"),('L3',5.95,2.15,'kit',"osma, stol ustidan 85 sm balandda"),('L4',5.0,5.05,'kid',"yassi, 46 sm"),('L5',5.15,8.45,'bed',"halqa, 60 sm"),('L6',4.95,1.55,'kit',"yassi LED, 40 sm, asosiy yorug'lik"),('L7',4.02,9.72,'bed',"karavot yoni osma, poldan 95 sm"),('L8',6.27,9.72,'bed',"karavot yoni osma, poldan 95 sm")]
SWT=[('V1','hall','B',.22,90,'1',"Koridor spotlari (V2 bilan o'tuvchan)",['hall']),('V2','liv','A',.42,90,'2',"Koridor spotlari; zal spotlari. Ikkalasi o'tuvchan",['hall','liv']),('V3','liv','A',2.49,90,'2',"Vanna spotlari; oyna yorug'ligi va ventilyator",['bath']),('V4','liv','B',3.45,90,'2',"L6 oshxona; L3 stol usti",['L6','L3']),('V5','liv','B',4.96,90,'1',"L4 bolalar xonasi",['L4']),('V6','liv','C',2.43,90,'3',"Zal spotlari (V2 bilan o'tuvchan); L1; L2 va LED lenta",['liv','L1','L2']),('V7','bed','D',8.2,90,'1',"L5 (V8 bilan o'tuvchan)",['L5']),('V8','bed','C',4.24,65,'2',"L7; L5 (o'tuvchan)",['L7','L5']),('V9','bed','C',6.05,65,'1',"L8",['L8'])]
WP=[('bath','A',2.23,105,'hc',"Dush smesiteli, issiq chapda, sovuq o'ngda, orasi 15 sm"),('bath','A',2.23,215,'m',"Dush boshi chiqishi"),('bath','A',3.145,100,'c',"Unitaz moduli, sovuq suv (aniq joyi modul pasportida)"),('bath','A',3.145,22,'S',"Unitaz kanalizatsiyasi Ø110"),('bath','D',1.785,58,'hc',"Rakovina, issiq chapda, sovuq o'ngda, orasi 15 sm"),('bath','D',1.785,48,'s',"Rakovina kanalizatsiyasi Ø50"),
('kit','D',.96,55,'hc',"Oshxona rakovinasi. Sovuqdan idish yuvgichga uch yo'lli kran"),('kit','D',.96,38,'s',"Rakovina Ø50, idish yuvgich uchun qo'shimcha chiqishli sifon"),('kit','A',5.17,60,'c',"Kir mashina, devorga botiq quti: kran va sifon"),('kit','A',5.17,52,'s',"Kir mashina kanalizatsiyasi Ø50"),('kit','A',6.42,130,'hc',"Kotyol: sovuq, issiq, isitish berish va qaytish. Joyi kotyol pasporti bo'yicha")]
TOT=sum(s[4] for s in SOK)
# ---- kabel uzunligi: shift orqali, har nuqtaga tushish bilan, 15% zaxira
def clen():
    L={};
    for c,*_ in LINE:
        if c[0]=='Y': continue
        P=[(wpt(r,s,p),h) for r,s,p,h,n,t,k in SOK if k==c]+[(wpt(r,s,p),h) for r,s,p,h,t,k in CAB if k==c]
        cur=SHIT;tot=1.2
        P=P[:]
        while P:
            q=min(P,key=lambda q:abs(q[0][0]-cur[0])+abs(q[0][1]-cur[1]));P.remove(q)
            tot+=abs(q[0][0]-cur[0])+abs(q[0][1]-cur[1])+(2.7-q[1]/100)*(2 if P else 1);cur=q[0]
        L[c]=tot*1.15
    for c,rs in(('Y1',('hall','liv','dress')),('Y2',('kit','bath','bed','kid'))):
        P=[p for r in rs for p in SPT.get(r,[])]+[(l[1],l[2]) for l in LMP if l[3] in rs];cur=SHIT;tot=1.2
        while P:
            q=min(P,key=lambda q:abs(q[0]-cur[0])+abs(q[1]-cur[1]));P.remove(q);tot+=abs(q[0]-cur[0])+abs(q[1]-cur[1]);cur=q
        for v in SWT:
            x,y=wpt(v[1],v[2],v[3])
            if any(k in rs or any(l[0]==k and l[3] in rs for l in LMP) for k in v[7]): tot+=(2.7-v[4]/100)*2+1.5
        L[c]=tot*1.15
    return L
CL=clen();C25=sum(v for k,v in CL.items() if k[0]=='R');C15=sum(v for k,v in CL.items() if k[0]=='Y')
# ---- chizmalar
def side(d):
    for t,x,y in(('A',3.38,-.10),('B',6.97,3.3),('C',3.38,10.13),('D',-.14,5.2)): d.c(x,y,.13,'#fff','#8a9296',1);d.tx(x,y+.05,t,15,'#5b6468',b=700)
def pl(furn=True,fade=True,lb=True):
    d=D('');base(d,furn,fade);side(d); return d
def rnames(d,pos,z=15):
    for k,(x,y) in pos.items(): d.tx(x,y,RN[k],z,'#8a9296',b=600,bg='#fff')
PG=[]
def sheet(t,sc,body): PG.append((t,sc,body))
tb=lambda h,rows,c='':f'<table class="{c}"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table>'
two=lambda s,h:f'<div class="two"><figure>{s}</figure><div>{h}</div></div>'
ol=lambda a:'<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
ul=lambda a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
cm=lambda v:f'{v*100:.0f}'
# 1 o'lchov
d=pl(False,False)
for k,p in P1.items(): lab(d,k,*p,area=True)
O=[('Ko\'cha eshigi',.52,1.49,'A'),]
d.dim(0,-.52,1.63,-.52);d.dim(1.78,-.52,3.51,-.52);d.dim(3.66,-.52,XE,-.52)
d.dim(0,2.62,3.51,2.62);d.dim(.22,2.33,.22,8.27,z=13);d.dim(.22,0,.22,2.03,z=13);d.dim(.22,8.42,.22,YE,z=13)
for a,b in((0,3.40),(3.55,6.55),(6.70,YE)): d.dim(4.1,a,4.1,b,z=13)
for a,b,c in((3.40,2.44,3.29),(3.40,5.09,5.94)): d.dim(a,b,a,c,z=12)
d.dim(3.40,3.29,3.40,5.09,z=12);d.dim(3.40,5.94,3.40,8.27,z=12);d.dim(0,8.16,2.56,8.16,z=12);d.dim(2.56,8.16,3.41,8.16,z=12);d.dim(2.62,2.10,3.42,2.10,z=12);d.dim(1.78,.50,2.79,.50,z=12)
for a,b in WIN: d.dim(6.62,a,6.62,b,z=12)
for a,b in zip(WIN,WIN[1:]): d.dim(6.62,a[1],6.62,b[0],z=11)
DR=[('E1',"Ko'cha eshigi, bor",'97 × 210'),('E2','Vanna','80 × 210'),('E3','Oshxona','85 × 210'),('E4','Bolalar xonasi','85 × 210'),('E5','Garderob va yotoqxona','85 × 210')]
for n,x,y in(('E1',1.0,-.14),('E2',3.02,2.26),('E3',3.58,2.86),('E4',3.58,5.5),('E5',2.98,8.35)): d.c(x,y,.15,'#fff',GRN,2);d.tx(x,y+.05,n,13,GRN,b=700)
for i,(a,b) in enumerate(WIN): d.tx(7.0,(a+b)/2+.05,f'O{i+1}',14,BLU,b=700,bg='#fff')
sheet("O'lchov va devorlar",'1:50',two(out(d),"<h3>Eshik o'rinlari (g'isht ochiqligi, sm)</h3>"+tb(('Belgi','Joyi','Ochiqlik'),DR)+"<h3>Derazalar (eni × balandligi)</h3>"+tb(('Belgi','Joyi',"O'lcham, sm",'Poldan, sm'),[('O1','Balkon eshigi','82 × 223','2'),('O2','Oshxona','83 × 140','85'),('O3','Bolalar xonasi','150 × 140','85'),('O4','Yotoqxona','148 × 140','85')])+"<h3>Birinchi kuni nimani tekshirish kerak</h3>"+ul(["Planda o'lcham mm da, jadvallarda sm da.","Shu varaqdagi har bir raqam joyida lazer bilan o'lchanadi va yoniga qizil bilan yoziladi. Raqamlar reja rasmidan olingan, xato 5 sm gacha.","Shift balandligi beton poldan betongacha. Loyihada 2,70 m deb olingan, tekshirilmagan.","Deraza balandliklari ham taxmin, chunki kesim chizmasi yo'q.","Kanalizatsiya stoyagi (Ø110) vannadagi shaxtada. Uning devordan masofasi va troynik balandligi o'lchanadi.","Ko'cha eshigi ostonasi: pol 9 sm ko'tariladi, eshik ochilishi kerak."])))
# 2 mebel
d=pl(True,False)
for t,x,y in(('160×90',1.75,3.98),('TV tumba 140×30',2.72,6.05),('Divan 235×152',.52,5.72),('Karavot 160×200',5.15,8.6),('Shkaf 359×55',1.8,9.72),('90×200',5.5,4.05),('90×200',5.5,6.1),('117×70',6.1,2.2),('Shkaf 134×50',.62,.75),('Dush 90×100',2.23,.95)): d.tx(x,y+.05,t,13,'#6b4a2f',b=600,bg='#fff')
d.dim(1.55,6.45,3.20,6.45,z=12);d.dim(2.55,4.75,3.51,4.75,z=12);d.dim(4.27,2.32,5.55,2.32,z=12) 
sheet("Mebel joylashuvi",'1:50',two(out(d),"<h3>O'lchamlar, sm</h3>"+tb(('Joyi','Mebel'),[('Koridor',"Shkaf 134×50×262, ilgich 66×42, oyna 60×170"),('Zal',"Stol 160×90, 6 stul, burchak divan 235×152, TV tumba 140×30×24, stolcha Ø64 va Ø40"),('Oshxona',"Pastki qator 245 va 158, chuqurligi 60. Tepa shkaf 34. Muzlatkich 60. Stol 117×70"),('Yotoqxona',"Karavot 160×200, tumba 2 ta 44, pardoz stoli 92×37, TV tumba 170×29"),('Garderob',"Ochiq shkaf 359×55×262, 5 bo'lim, oyna 66×200"),('Bolalar',"Karavot 2 ta 90×200, stol 116×50, shkaf 2 ta 110×47×250"),('Vanna',"Rakovina tumbasi 73×46, unitaz ustida shkaf 70×20")])+"<p>Mebel keyin olinadi. Bu varaq rozetka, suv va chiroq joylarini mebelga bog'lash uchun kerak.</p><p><b>Mebel buyurtmasi:</b> suvoq va pol tugagach, usta joyida qayta o'lchaydi. Bu varaqdan to'g'ridan-to'g'ri kesilmaydi.</p>"))
# 3 pol
d=pl(False,True);LAMC,TC='#ecd9bd','#e4e8ea'
bg=D('')
def grid(r,ox,oy,xs=1):
    x0,y0,x1,y1,_=ROOM[r];bg.r(x0,y0,x1,y1,TC,'none',0);y=oy
    while y>y0+.01: bg.l((x0,y),(x1,y),st='#9aa4a8',w=.9);y-=.6
    x=ox
    while x<x1-.01:
        if x>x0+.01: bg.l((x,y0),(x,y1),st='#9aa4a8',w=.9)
        x+=1.2
for r in('liv','bed','kid','dress'):
    x0,y0,x1,y1,_=ROOM[r];bg.r(x0,y0,x1,y1,LAMC,'none',0);y=y0+.2;i=0
    while y<y1: bg.l((x0,y),(x1,y),st='#d3b98f',w=.7);y+=.2
grid('hall',0,2.33);grid('bath',1.78,2.18);grid('kit',3.66,3.40)
d.o=bg.o+d.o
for k,(x,y) in dict(hall=(.95,1.0),bath=(2.7,1.3),kit=(5.2,1.6),liv=(1.75,5.0),kid=(5.2,5.0),bed=(5.2,8.3),dress=(1.7,9.1)).items(): d.tx(x,y,RN[k],16,b=700,bg='#fff');d.tx(x,y+.24,'keramogranit' if k in('hall','bath','kit') else 'laminat',14,bg='#fff')
for p in(((0+.52,2.33),(1.63,2.33)),((2.62,2.25),(3.42,2.25)),((3.58,2.44),(3.58,3.29))): d.l(*p,st=HOT,w=5)
def cut(h,title):
    y=0;o=f'<div class="cut"><b>{title}</b>'
    for n,t,c in h: o+=f'<div><i style="height:{t*.42:.1f}mm;background:{c}"></i><span>{n}, {t} mm</span></div>'
    return o+f'<div><i style="height:6mm;background:#b9bfc2"></i><span>Beton plita</span></div></div>'
sheet("Pol qoplamasi va qatlamlar",'1:50',two(out(d),'<div class="cuts">'+cut([('Laminat va tagligi',10,'#d9b27c'),('Styajka, ichida quvur 16 mm',60,'#cfd3d5'),('Issiqlik izolyatsiyasi',20,'#f2b8a6')],'Zal, garderob')+cut([('Keramogranit va yelim',15,'#eceff0'),('Styajka, ichida quvur 16 mm',55,'#cfd3d5'),('Issiqlik izolyatsiyasi',20,'#f2b8a6')],'Koridor, vanna, oshxona')+cut([('Laminat va tagligi',10,'#d9b27c'),('Styajka',80,'#cfd3d5')],'Yotoqxona, bolalar')+"</div><p><b>Toza pol hamma xonada bitta tekislikda: beton plitadan +90 mm.</b> Shuning uchun kafel ostida styajka 5 mm past quyiladi.</p>"+ul(["Qizil chiziq: kafel va laminat tutashuvi, eshik tagida yashirin profil bilan.","Kafel 60×120, chok 2 mm. Butun plita eshik tomondan boshlanadi, kesik mebel ostiga tushadi.","Dush joyida pol trapga 1,5 dan 2% gacha nishab. Vanna poli eshik oldida 5 dan 10 mm gacha pastroq bo'lsa, suv chiqmaydi.","Gidroizolyatsiya: vanna poli to'liq, dush devorlari 2 m gacha, burchaklarga lenta. Ikki qatlam.","Laminat eni bo'ylab emas, deraza yorug'ligi yo'nalishida (chizmada chapdan o'ngga) yotqiziladi. Devordan 10 mm oraliq.","Devor bo'ylab dempfer lenta, zal styajkasida chok zal o'rtasidan (K4 va K5 orasidan).","80 mm styajka kvadratiga taxminan 160 kg yuk. Yotoqxonalarda tagiga 20 mm izolyatsiya qo'yilsa, yengilroq bo'ladi."])))
# 4 issiq pol
s=open('svg/issiq_pol.svg').read();s=s[s.index('>')+1:s.rindex('</svg>')];d=D('');d.o=[s]
Dt=json.load(open('data.json'))
sheet("Issiq pol",'1:50',two(out(d),"<h3>Konturlar</h3>"+tb(('Kontur','Joyi','Maydon, m²','Qadam, sm','Uzunlik, m'),[(l['n'],e(l['name']),str(l['area']).replace('.',','),l['step'],l['len']) for l in Dt['loops']]+[('Jami','',str(Dt['warm']).replace('.',','),'',Dt['pipe'])])+ul(["Quvur PEX yoki PE-RT 16×2. 290 m olinadi. Har kontur ulanmagan bitta quvur, polda ulagich bo'lmaydi.","Kollektor shkafi (KL) koridor shkafi ichida, poldan 20 dan 80 sm gacha. Nasos-aralashtirish uzeli bilan.","Kontur uzunligi har xil, shuning uchun kollektorda rotametr bilan sozlanadi.","Mebel va dush trapi ostiga quvur yotqizilmaydi. Divan, TV tumba, shkaf va oshxona joyi chizmada bo'sh.","Styajkadan oldin bosim ostida sinaladi va styajka bosim ostida quyiladi. Bosim qiymati quvur pasportidan, odatda 6 bar.","Styajka to'liq qurigach (odatda 28 kun) harorat asta ko'tariladi. Quritish uchun issiq pol yoqilmaydi.","Suv harorati 30 dan 40 °C gacha, laminat ostida pol yuzasi 27 °C dan oshmaydi.","Styajkadan oldin har xona ruletka bilan rasmga olinadi."])+"<p>Yotoqxona va bolalar xonasida radiator: har biri 11 seksiya, deraza ostida. Yakuniy isitish hisobini isitish ustasi tasdiqlaydi.</p>"))
# 5 shift
d=pl(False,True);bg=D('')
for r in('hall','bath','liv','dress'): x0,y0,x1,y1,_=ROOM[r];bg.r(x0,y0,x1,y1,'#fbeccd','none',0)
bg.r(1.78,0,2.79,.36,'#8a9296','none',0);d.o=bg.o+d.o
n=0;rows=[]
for r,l in SPT.items():
    x0,y0,x1,y1,_=ROOM[r];c=[]
    for x,y in l:
        n+=1;d.c(x,y,.08,'#ffd466',OR_,2);d.tx(x+.12,y+.05,n,12,INK,'start',600);c.append(f'<b>{n}</b>: {cm(x-x0)} / {cm(y-y0)}')
    rows.append((RN[r],', '.join(c)))
NSP=n
for t,x,y,r,_ in LMP:
    x0,y0,x1,y1,_n=ROOM[r]
    d.c(x,y,.13,'#ffe9b0',OR_,2.2);d.tx(x+(.33 if t=='L2' else 0),y+(.05 if t=='L2' else -.18),t,14,OR_,b=700,bg='#fff')
d.l((1.516,5.95),(1.516,8.0),st=INK,w=4);d.l((.05,2.4),(.05,8.2),st='#e0483a',w=5)
rows.append(('Lyustralar',', '.join(f'<b>{t}</b>: {cm(x-ROOM[r][0])} / {cm(y-ROOM[r][1])} ({RN[r].lower()})' for t,x,y,r,_ in LMP)))
rnames(d,dict(kit=(5.6,3.1),kid=(5.9,4.2),bed=(5.9,7.5)))
sheet("Shift rejasi",'1:50',two(out(d),"<h3>Balandliklar, toza poldan</h3>"+tb(('Zona','Shift','Balandlik'),[('Sariq: zal, koridor, vanna, garderob',"gipsokarton, 33 m². Vannada namga chidamli (yashil)",'2,62 m'),('Oq: oshxona, yotoqxona, bolalar',"shpatlyovka va bo'yoq",'2,70 m')])+f"<h3>Spot markazlari, sm (chap devordan / yuqori devordan)</h3>"+tb(('Xona','Raqam: masofa'),rows)+ul([f"Jami {NSP} spot, 7 Vt, 3000 K, CRI 90. Vannadagi 4 tasi IP44, dush ustidagisi IP65.","Teshik o'lchami sotib olingan spot pasportidan. Spot oldin olinadi, keyin teshiladi.","Profil spotga to'g'ri kelsa, profil suriladi, spot emas.","Qizil chiziq: zalning chap devori bo'ylab LED chizig'i, 5,8 m, shift va devor orasida 3 sm tirqishda, 24 V, 3000 K. Blok garderob shifti ustida, yechiladigan qopqoqli.","Qora chiziq: trek (L2), 2 m. Tagida taxta mustahkamlagich qo'yiladi.","Balandliklar taxmin: beton shift o'lchangach qayta yoziladi."])))
# 6 yoritish ulanishi
d=pl(True,True);col=dict(hall='#c4392b',liv='#1f7a4d',bath='#2673b8',dress='#8a9296',L1='#b0246f',L2='#6a4b2f',L3='#d9781c',L4='#3b3fae',L5='#00858a',L6='#7a5a00',L7='#8c4bb0',L8='#8c4bb0')
lp={t:(x,y) for t,x,y,_,_ in LMP}
for r,l in SPT.items():
    p=l if r!='liv' else [l[0],l[2],l[4],l[6],l[8],l[9],l[10],l[7],l[5],l[3],l[1]]
    d.l(*p,st=col[r],w=2)
    for x,y in l: d.c(x,y,.075,'#ffd466',col[r],2)
for v in SWT:
    x,y=wpt(v[1],v[2],v[3]);dx,dy=ins(v[2],.42 if v[0] in('V8','V9') else .13)
    for k in v[7]:
        t=lp.get(k) or min(SPT[k],key=lambda q:(q[0]-x)**2+(q[1]-y)**2);d.l((x+dx,y+dy),t,st=col[k],w=1.8,x='stroke-dasharray="7 5"')
for t,(x,y) in lp.items(): d.c(x,y,.17,'#fff',col[t],2.5);d.tx(x,y+.05,t,13,col[t],b=700)
for v in SWT:
    x,y=wpt(v[1],v[2],v[3]);dx,dy=ins(v[2],.42 if v[0] in('V8','V9') else .13);d.r(x+dx-.13,y+dy-.1,x+dx+.13,y+dy+.1,INK,INK,1);d.tx(x+dx,y+dy+.05,v[0],12,'#fff',b=700)
d.r(1.45,8.52,1.75,8.66,'#fff',col['dress'],2);d.tx(1.6,8.63,'HD',11,b=700)
sheet("Yoritish va viklyuchatellar",'1:50',two(out(d),"<h3>Viklyuchatellar</h3>"+tb(('Belgi','Devor','Chapdan, sm','Balandlik','Klavish','Nimani yoqadi'),[(v[0],f'{RN[v[1]]}, {v[2]}',cm(off(v[1],v[2],v[3])),v[4],v[5],v[6]) for v in SWT],'s')+"<h3>Chiroqlar</h3>"+tb(('Belgi','Xona','Turi'),[(t,RN[r],z) for t,_,_,r,z in LMP],'s')+ul(["Masofa devorga qarab turganda chap burchakdan. Devor harflari chizmada: A yuqori, B o'ng, C past, D chap. Yotoqxonaning D devori garderobga ochiq, u yerda C devordan o'lchang.","O'tuvchan (ikki joydan yoqiladigan) juftlik: V1 va V2, V2 va V6, V7 va V8. Ular orasiga uch simli kabel tortiladi.","Garderob: harakat datchigi (HD), viklyuchatelsiz. Oshxona shkafi tagidagi LED o'z viklyuchateli bilan."])))
# 7 rozetka
d=pl(True,True);rows=[]
cc=dict(zip([l[0] for l in LINE],['#8a9296','#8a9296','#00858a','#c4392b','#3b3fae','#1f7a4d','#d9781c','#b0246f','#00858a','#6a4b2f','#2673b8','#2673b8','#8c4bb0','#8c4bb0']))
for i,(r,s,p,h,k,t,c) in enumerate(SOK,1):
    x,y=wpt(r,s,p);dx,dy=ins(s,.15);j={22:(0,.0),24:(-.02,.0)}.get(i,(0,0))
    if i==24: dx-=.10
    if i==22: dx+=.04
    if i==25: dx+=.05
    d.c(x+dx,y+dy,.125,'#fff',cc[c],2.6);d.tx(x+dx,y+dy+.045,i,12.5,cc[c],b=700)
    rows.append((i,f'{RN[r]}, {s}',cm(off(r,s,p)),h,k,c,t))
for i,(r,s,p,h,t,c) in enumerate(CAB,1):
    x,y=wpt(r,s,p);dx,dy=ins(s,.15);d.r(x+dx-.12,y+dy-.11,x+dx+.12,y+dy+.11,'#fff',cc[c],2.4);d.tx(x+dx,y+dy+.045,f'K{i}',11,cc[c],b=700)
    rows.append((f'K{i}',f'{RN[r]}, {s}',cm(off(r,s,p)),h,'kabel',c,t))
d.r(.02,.08,.30,.40,'#fff',VIO,3);d.tx(.16,.28,'Shit',11,VIO,b=700)
sheet("Rozetkalar",'1:50',two(out(d),tb(('№','Xona, devor','Chapdan, sm','Balandlik, sm','Dona','Liniya','Nima uchun'),rows,'xs')+f"<p>Jami {TOT} rozetka va {len(CAB)} kabel uchi. Masofa devorga qarab turganda chap burchakdan, balandlik toza poldan, blok markazigacha. Beton poldan belgilasangiz, 9 sm qo'shing. Yotoqxonaning D devorida C devordan o'lchang. Vannada ikkalasi IP44, dush chetidan 60 sm dan uzoqda.</p>"))
# 8 shit
def panel():
    W,H=1900,900;o=[];T=lambda x,y,t,z=20,a='middle',b=400,f=INK:o.append(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" font-weight="{b}" fill="{f}">{e(t)}</text>');L=lambda *p,w=3,c=INK:o.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="{c}" stroke-width="{w}"/>');B=lambda x,y,w,h,f='#fff':o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="2.5"/>')
    T(950,28,"Kirish kabeli, 220 V, ko'cha eshigi yonidan",20,b=600);L((950,40),(950,70));B(820,70,260,58);T(950,95,'Asosiy avtomat 2P C40',18,b=600);T(950,118,'* ajratilgan quvvatga qarab',15);L((950,128),(950,150));B(820,150,260,50);T(950,181,'Kuchlanish relesi 40 A',18,b=600);L((950,200),(950,232));L((326,232),(1654,232),w=6)
    x=70;U=dict(U1=4,U2=3,U3=3,U4=4);i=0;st=128
    for u,k in U.items():
        c=x+(k*st)/2;L((c,232),(c,265));B(c-105,265,210,58,'#eef3f6');T(c,290,f'{u}: УЗО 2P 40 A',18,b=600);T(c,313,'30 mA, A turi',16);L((c,323),(c,352));L((x+st/2,352),(x+k*st-st/2,352),w=5)
        for j in range(k):
            n,t,cb,br,_=LINE[i];i+=1;m=x+st*j+st/2;L((m,352),(m,385));B(m-52,385,104,60);T(m,410,n,20,b=700);T(m,434,br,18);L((m,445),(m,520));T(m+8,490,'',10)
            o.append(f'<text transform="translate({m-6} 860) rotate(-90)" font-size="19" fill="{INK}" font-weight="600">{e(t)}</text><text transform="translate({m+18} 860) rotate(-90)" font-size="17" fill="#5b6468">{cb} mm², taxminan {CL[n]:.0f} m</text>')
        x+=k*st+16
    return f'<svg viewBox="0 0 {W} {H}" style="width:378mm;height:179mm" font-family="Golos Text,Arial,sans-serif">'+''.join(o)+'</svg>'
sheet("Elektr shit sxemasi",'sxema',panel()+'<div class="c2">'+ul(["Shit koridor shkafi ichida, poldan 150 sm markazda, 36 modul (rele bilan 27 ta band, qolgani zaxira). Eshigi doim ochiladigan bo'lsin.","Kabel Uzkabel ВВГнг-LS, mis, uch simli: faza, nol, yer. Yer simi hamma rozetkaga boradi.","Har УЗО guruhining noli alohida shinada. Guruhlar nolini birlashtirish mumkin emas."])+ul([f"Kabel hisobi zaxira bilan: 3×2,5 dan {math.ceil(C25/10)*10} m, 3×1,5 dan {math.ceil(C15/10)*10} m. Trassa shift orqali.","Elektr plita qo'yilsa, alohida 3×6 va C32 kerak. Hozir gaz plita va elektr pech deb olingan.","* Uyga ajratilgan quvvatni elektr tarmog'idan so'rang. 25 A ajratilgan bo'lsa, asosiy avtomat C25 bo'ladi.","Kuchlanish relesi tavsiya, hisobda alohida yozilmagan."])+'</div>')
# 9 suv
import re
s=open('svg/suv.svg').read();s=s[s.index('>')+1:s.rindex('</svg>')]
s,_k=re.subn(r'<circle[^>]*r="13(?:\.0)?"[^>]*/>\s*(?:<text[^>]*>[1-7]</text>|<g[^>]*>.*?</g>)','',s);assert _k==7,_k
d=D('');d.o=[s];side(d)
for t,x,y in(('1, 2',2.4,.92),('3, 4',3.13,.66),('5, 6',2.08,1.78),('7, 8',4.02,.98),('9, 10',5.17,.34),('11',6.42,.30)):
    w=.10+.042*len(t);d.r(x-w,y-.12,x+w,y+.12,'#fff',INK,2.2);d.tx(x,y+.05,t,13.5,b=700)
rows=[(i,f'{RN[r]}, {s_}',cm(off(r,s_,p)),h,dict(hc='issiq + sovuq',c='sovuq',m='aralash',s='Ø50',S='Ø110')[t],z) for i,(r,s_,p,h,t,z) in enumerate(WP,1)]
sheet("Suv va kanalizatsiya",'1:50',two(out(d),tb(('S №','Xona, devor','Chapdan, sm','Balandlik, sm','Turi','Izoh'),rows,'s')+ul(["Masofa devorga qarab turganda chap burchakdan, balandlik toza poldan. Beton poldan belgilansa, 9 sm qo'shiladi. Dush devori shaxta yuzasidan o'lchanadi.","Kirishda (ko'cha eshigi yonida): asosiy kran, filtr, bosim reduktori, hisoblagich. Ochib ko'riladigan joyda.","Suv quvuri PPR 25 mm magistral, 20 mm nuqtalarga. Issiq suvga armaturali.","Kanalizatsiya nishabi: Ø50 metrga 3 sm, Ø110 metrga 2 sm. 90° burilish o'rniga ikki 45°.","Kir mashinadan stoyakkacha taxminan 3,5 m, nishabga 10,5 sm kerak. Oshxona trubasi pastki shkaf orqasidan o'tadi.","Dush trapi devor yonida, Ø50, suvli va quruq zatvorli.","Suvoqdan oldin bosim bilan sinaladi, kamida 1 soat tomchi yo'qligi tekshiriladi, keyin rasmga olinadi.","Shaxtada reviziya lyuki, 40×60 sm, kafel ostida yashirin."])+"<p><b>Avval o'lchang:</b> stoyak (ST) vannadagi shaxtada. Troynik balandligi unitaz (Ø110) va oshxona (Ø50) nishabiga yetishini styajkadan oldin tekshiring.</p><p>Gaz trubasi va kotyol mo'risi bu to'plamda yo'q: ularni gaz xizmati loyihasi belgilaydi. Gaz trubasi devorga yopilmaydi.</p>"))
# ---- razvertkalar
Hh=2.70
class El:
    def __init__(s,r,sd,L,H=Hh): s.d=D('');s.r=r;s.s=sd;s.L=L;s.H=H
    def b(s,u0,z0,u1,z1,f='#fff',st=INK,w=1.2,x=''): s.d.r(u0,s.H-z1,u1,s.H-z0,f,st,w,x)
    def t(s,u,z,t,q=9,f=INK,b=400,bg=None,a='middle'): s.d.tx(u,s.H-z,t,q,f,a,b,bg=bg)
    def l(s,*p,**k): s.d.l(*[(u,s.H-z) for u,z in p],**k)
    def P(s,p): return off(s.r,s.s,p)
    def hd(s,us,z,q=8):
        for a,b in zip(us,us[1:]): s.d.dim(a,s.H-z+.09,b,s.H-z+.09,f'{(b-a)*100:.0f}',z=q)
    def vd(s,u,zs,q=8):
        for a,b in zip(zs,zs[1:]): s.d.dim(u,s.H-b,u,s.H-a,f'{(b-a)*100:.0f}',z=q)
    def pts(s):
        for i,(r,sd,p,h,k,t,c) in enumerate(SOK,1):
            if (r,sd)==(s.r,s.s):
                u=s.P(p);w=.036*k
                s.b(u-w,h/100-.036,u+w,h/100+.036,'#fff',VIO,1.6)
                for j in range(k): s.d.c(u-w+.036+.072*j,s.H-h/100,.02,'#fff',VIO,1)
                s.t(min(max(u-(.12 if i==24 else 0),.20),s.L-.17),h/100+(-.15 if i in(22,12,13) else .06),f'{i}: h{h}',8,VIO,700,'#fff')
        for i,(r,sd,p,h,t,c) in enumerate(CAB,1):
            if (r,sd)==(s.r,s.s): u=s.P(p);s.b(u-.04,h/100-.04,u+.04,h/100+.04,'#fff',VIO,1.6,'stroke-dasharray="3 2"');s.t(u,h/100+.06,f'K{i}: h{h}',8,VIO,700,'#fff')
        for v in SWT:
            if (v[1],v[2])==(s.r,s.s): u=s.P(v[3]);s.b(u-.04,v[4]/100-.04,u+.04,v[4]/100+.04,INK,INK,1);s.t(max(u,.17),v[4]/100+(.12 if v[0] in('V8','V9') else .07),f'{v[0]}: h{v[4]}',8,INK,700,'#fff')
        for i,(r,sd,p,h,t,z) in enumerate(WP,1):
            if (r,sd)==(s.r,s.s):
                u=s.P(p);q=[(u-.075,HOT),(u+.075,BLU)] if t=='hc' else [(u,dict(c=BLU,m=GRN,s=BRN,S=BRN)[t])]
                for a,c in q: s.d.c(a,s.H-h/100,.03 if t!='S' else .055,'#fff',c,2.4)
                rt=u>s.L-.42;s.t(u+(-1 if rt else 1)*(.13 if t!='hc' else .14)+(.26 if i==3 else 0),h/100+(-.17 if i==3 else .02 if i==9 else -.015),f'S{i}: h{h}',8,BRN if t in'sS' else GRN if t=='m' else BLU,700,'#fff','end' if rt else 'start')
    def end(s,name,mm=.4,foot=True):
        s.d.r(0,0,s.L,s.H,'none',INK,2.5);s.l((-.12,0),(s.L+.12,0),w=4)
        s.t(s.L/2,-.40,name,12,b=700)
        return out(s.d,mm,(-24,-6,s.L*100+34,s.H*100+50))
def tiles(E,u0,u1,z1,skip=(),off0=0):
    z=0
    while z<z1-.001:
        zt=min(z+.6,z1);E.b(u0,z,u1,zt,'#f3f1ec','#9aa4a8',.8);u=u0+(off0 or 1.2)
        while u<u1-.005: E.l((u,z),(u,zt),st='#9aa4a8',w=.8);u+=1.2
        z=zt
HB=2.62
def bathA():
    E=El('bath','A',1.73,HB);tiles(E,0,1.01,HB);tiles(E,1.01,1.73,1.22);E.b(1.01,1.25,1.73,HB,'#e7d3bd');E.l((1.37,1.25),(1.37,HB));E.b(1.01,1.22,1.73,1.25,'#fff')
    E.b(1.19,.33,1.55,.42,'#fff');E.b(1.24,.96,1.49,1.12,'#d9b27c');E.l((1.01,0),(1.01,HB),w=2);E.t(.5,1.75,'shaxta',9,'#5b6468',bg='#fff');E.t(1.37,1.95,'shkaf 70×20',9,'#5b6468',bg='#e7d3bd');E.pts();E.hd((0,1.01,1.73),-.10);E.vd(-.10,(0,.6,1.2,1.8,2.4,HB)); return E.end('A devor: dush va unitaz')
def bathB():
    E=El('bath','B',2.18,HB);tiles(E,0,2.18,HB);E.b(1.45,1.14,1.95,1.16,'#d9b27c');E.t(1.75,1.03,'sochiq ilgichi',8,'#5b6468',bg='#fff');E.pts();E.hd((0,2.18),-.10); return E.end('B devor')
def bathC():
    E=El('bath','C',1.73,HB);tiles(E,0,1.73,HB);E.b(.09,0,.89,2.10,'#fff');E.t(.49,1.0,'eshik E2',10);E.hd((0,.09,.89,1.73),-.10); return E.end('C devor: eshik')
def bathD():
    E=El('bath','D',2.18,HB);tiles(E,0,2.18,HB);E.b(.03,.32,.76,.83,'#e7d3bd');E.t(.39,.74,'tumba 73',9,'#5b6468');E.b(.03,1.13,.76,2.07,'#e8f1f5');E.t(.39,1.6,'oyna 73×94',9,'#5b6468')
    E.b(.82,0,1.82,2.0,'none','#5b88a5',1.6,'stroke-dasharray="6 4"');E.t(1.32,1.6,'dush, oyna h200',8.5,'#5b88a5',bg='#fff');E.b(1.82,0,2.18,HB,'#d5dadc');E.t(2.0,1.3,'shaxta',8,'#5b6468');E.pts();E.hd((0,.76,.82,1.82,2.18),-.10,7); return E.end('D devor: rakovina va dush')
sheet("Vanna: devor kafeli",'1:25',f'<div class="row">{bathA()}{bathB()}{bathC()}{bathD()}</div>'+'<div class="c2">'+ul(["Keramogranit 60×120, yotiq, chok 2 mm. Pastdan butun plita, kesik (22 sm) shift tagida.","Dush devorlari A va D: bir xil marmar naqsh. Rasmdagi bej variant xohlansa, shu ikki devorga beriladi."])+ul(["Aralash balandliklar: smesitel 105, tugma markazi 104, oyna pasti 113, rozetka 100.","Tashqi burchak 45° kesiladi yoki latun rangli profil. Teshiklar plita yotqizilishidan oldin belgilanadi."])+'</div>')
def kitA():
    E=El('kit','A',3.10);E.b(0,0,2.46,.86,'#e7d3bd');
    for u in(.61,1.21,1.81): E.l((u,0),(u,.86))
    for u,t in((.3,'burchak'),(.91,'idish yuvgich'),(1.51,'kir mashina'),(2.12,'pech')): E.t(u,.72,t,9,'#5b6468')
    E.b(0,.86,2.48,.90,'#fff');E.b(0,.90,2.48,1.45,'#f3f1ec','#9aa4a8');E.b(0,1.45,1.79,2.18,'#e7d3bd');E.b(0,2.18,1.79,2.69,'#f6f0e4');E.b(1.79,1.62,2.42,2.69,'#f6f0e4');E.b(2.42,1.45,3.04,2.69,'#f6f0e4')
    for u in(.45,.9,1.34): E.l((u,1.45),(u,2.69))
    E.t(.9,2.4,'tepa shkaf, chuqurligi 34',9,'#5b6468',bg='#f6f0e4');E.t(2.1,2.42,'vityajka',9,'#5b6468');E.t(2.73,2.42,'kotyol shkafi',9,'#5b6468');E.pts()
    E.hd((0,.61,1.21,1.81,2.46,3.10),-.10);E.vd(-.10,(0,.86,.90,1.45,2.18,2.69)); return E.end("A devor: ish joyi",.5)
def kitD():
    E=El('kit','D',3.40);E.b(.11,0,.96,2.10);E.t(.53,1.0,'eshik E3',10);E.b(1.19,0,1.80,2.69,'#f6f0e4');E.t(1.49,1.5,'muzlatkich',9,'#5b6468');E.b(1.85,0,2.78,.86,'#e7d3bd');E.b(1.82,.86,3.40,.90);E.b(2.78,0,3.40,.86,'#e7d3bd');E.b(1.82,.90,3.40,1.45,'#f3f1ec','#9aa4a8');E.b(3.06,1.45,3.40,2.69,'#f6f0e4');E.b(2.22,.80,2.66,.90,'#cfd3d5');E.t(2.44,1.02,'rakovina',9,'#5b6468',bg='#fff');E.pts();E.hd((0,.11,.96,1.19,1.80,2.78,3.40),-.10); return E.end("D devor: rakovina va muzlatkich",.5)
sheet("Oshxona: devorlar",'1:20',f'<div class="row">{kitA()}{kitD()}</div>'+'<div class="c2">'+ul(["Fartuk 90 dan 145 sm gacha: marmar naqshli keramogranit, butun bo'lak bilan. Rozetka markazi 110 sm. Gaz trubasi yonidagi rozetka masofasini gaz ustasi tekshiradi.","Muzlatkich, pech, kir mashina va idish yuvgich keyin olinadi. Chiqishlar 60 sm li standart joyga mo'ljallangan.","Kir mashina va pech rozetkasi qatorning o'ng yonida, ochiq joyda, yetib borish oson. Mashina orqasiga qo'yilmaydi."])+ul(["Kotyol shkafida yuqori va pastda shamollatish panjarasi. Kotyol bilan shkaf orasidagi masofa pasport bo'yicha.","Oshxona mebelini ishlab chiqaruvchi o'z chizmasini bersa, suv va rozetka shunga qayta solishtiriladi. Shundan keyin devor shtroblanadi.","Gaz plita yoki varka paneli gazda bo'lsa, gaz krani joyini gaz ustasi belgilaydi."])+'</div>')
def zalD():
    E=El('liv','D',5.94,HB)
    for i in range(41): u=8.27-(5.80+i*.06)-.04;E.b(u,.08,u+.04,HB,'#b98d68','#8a6242',.4)
    E.b(0,0,2.42,.66,'none','#5b6468',1.2,'stroke-dasharray="6 4"');E.t(1.2,.25,'divan 235',10,'#5b6468',bg='#fff');E.b(.795,1.26,1.745,1.98,'#fff');E.t(1.27,1.6,'rasm 95×72',9,'#5b6468');E.b(3.77,1.10,4.77,2.10,'none','#5b6468',1.2,'stroke-dasharray="6 4"');E.t(4.27,1.6,'rasm',9,'#5b6468')
    E.b(0,HB-.03,5.87,HB,'#f7c9b8','#e0483a',.8);E.t(4.2,HB-.14,"LED chizig'i 5,8 m",9,HOT);E.pts();E.hd((0,2.50,5.94),-.10);E.vd(-.10,(0,HB)); return E.end("D devor: 41 reyka, divan orqasi")
def zalB():
    E=El('liv','B',5.94,HB)
    for a,b,t in((.11,.96,'eshik E3'),(2.76,3.61,'eshik E4')): E.b(a,0,b,2.10);E.t((a+b)/2,1.0,t,10)
    E.b(3.82,.18,5.22,.42,'#b98d68');E.t(4.52,.27,'osma tumba 140×30',9,'#fff');E.b(3.895,.78,5.145,1.486,'#dfe4e6');E.t(4.52,1.38,'televizor 55 dyuym',9,'#5b6468');E.pts();E.hd((0,.11,.96,2.76,3.61,3.82,5.22,5.94),-.10); return E.end("B devor: televizor")
sheet("Zal: devorlar",'1:25',f'<div class="side"><figure>{zalD()}{zalB()}</figure><div><h3>D devor</h3>'+ul(["Reyka 40×16 mm, oraliq 20 mm, qadam 60 mm, 41 dona. Tagidagi devor to'q jigarrang bo'yaladi. Chetida latun rangli profil."])+'<h3>B devor</h3>'+ul(["Televizor uchun rozetkadan tumbagacha yashirin truba Ø50. Gazoblokka tumba va TV kimyoviy anker bilan mahkamlanadi."])+'</div></div>')
def bedC():
    E=El('bed','C',3.10)
    for a,b in((3.68,4.30),(6.02,6.72)):
        k=0
        while a+k*.06+.034<b: u=6.76-(a+k*.06)-.04;E.b(u,0,u+.04,Hh,'#b98d68','#8a6242',.4);k+=1
    E.b(.11,0,3.06,1.05,'#c9a27c');E.b(.73,.10,2.49,.98,'#efe6db','#5b6468');E.t(1.61,.5,'karavot 160×200',10,'#5b6468')
    for x in(4.02,6.27): u=6.76-x;E.b(u-.22,.22,u+.22,.44,'#b98d68');E.l((u,1.16),(u,Hh));E.d.c(u,Hh-.95,.05,'#ffe9b0',OR_,1.6)
    E.t(2.62,1.25,'L7',9,OR_,700,'#fff');E.t(.62,1.25,'L8',9,OR_,700,'#fff');E.pts();E.hd((0,.74,2.46,3.10),-.10);E.vd(-.10,(0,1.05,Hh)); return E.end('C devor: karavot orqasi',.5)
def bedA():
    E=El('bed','A',3.10);E.b(.04,.56,.96,.74,'#f6f0e4');E.t(.5,.62,'pardoz stoli 92',8.5,'#5b6468');E.b(.26,.95,.74,1.85,'#e8f1f5');E.t(.5,1.5,'oyna 48×90',8.5,'#5b6468');E.b(1.06,.24,2.76,.46,'#b98d68');E.t(1.91,.32,'TV tumba 170',9,'#fff');E.b(1.35,.95,2.47,1.583,'#dfe4e6');E.t(1.91,1.47,'televizor 50 dyuym',8.5,'#5b6468');E.pts();E.hd((0,1.06,2.76,3.10),-.10); return E.end('A devor: televizor va pardoz stoli',.5)
sheet("Yotoqxona: devorlar",'1:20',f'<div class="row">{bedC()}{bedA()}</div>'+'<div class="c2">'+ul(["Karavot ikki yonida reyka: 21 dona, 40×16 mm, qadam 60 mm, poldan shiftgacha. O'rtadagi 172 sm devor to'qroq iliq bej.","Karavot orqasidagi yog'och panel (105 sm) mebel bilan birga olinadi, rozetka va viklyuchatel shu panelga chiqariladi."])+ul(["L7 va L8 shiftdan osiladi, markazi poldan 95 sm. Shiftda ilgak va kabel oldindan qoldiriladi.","Karavot boshqa o'lchamda olinsa, L7, L8, 12, 13 va V8, V9 birga suriladi."])+'</div>')
# pardoz jadvali
FN=[('Koridor','Keramogranit 60×120, marmar',"Iliq qum rangi bo'yoq",'Gipsokarton, oq mat'),('Zal','Laminat 32-klass, iliq eman',"Bo'yoq; divan orqasi: yong'oq rangli reyka",'Gipsokarton, oq mat, LED'),('Oshxona','Keramogranit 60×120, marmar',"Yuviladigan bo'yoq; fartuk: marmar",'Bo\'yoq, oq mat'),('Vanna','Keramogranit 60×120, sirpanmaydigan','Keramogranit 60×120, shiftgacha','Namga chidamli gipsokarton'),('Yotoqxona','Laminat 32-klass',"Bo'yoq; karavot tomoni: reyka va to'qroq bej",'Bo\'yoq, oq mat'),('Garderob','Laminat 32-klass',"Bo'yoq",'Gipsokarton, oq mat'),('Bolalar','Laminat 32-klass',"Bo'yoq; yon devorlar 125 sm gacha och yashil-kulrang",'Bo\'yoq, oq mat')]
SW=[('#ddd0bf','Asosiy devor','iliq qum rangi, mat, yuviladigan'),('#c3cbc4','Bolalar xonasi','och yashil-kulrang'),('#c9bba8','Karavot devori','to\'qroq iliq bej'),('#4b2e20','Reyka','to\'q yong\'oq'),('#c79c6c','Laminat','iliq eman'),('#eceae6','Kafel','oq marmar, kulrang tomir'),('#b08d57','Metall','mat latun')]
sheet("Pardoz va eshiklar",'jadval',"<h3>Xonalar bo'yicha pardoz</h3>"+tb(('Xona','Pol','Devor','Shift'),FN)+'<h3>Ranglar</h3><div class="sw">'+''.join(f'<div><i style="background:{c}"></i><b>{a}</b>{b}</div>' for c,a,b in SW)+'</div><div class="c2"><div><h3>Ichki eshiklar, 4 dona</h3>'+tb(('Belgi','Joyi','Ochiqlik, sm','Polotno, sm'),[('E2','Vanna','80 × 210','70 × 200, tagida 1 sm tirqish'),('E3','Oshxona','85 × 210','70 yoki buyurtma 75 × 200, tagida 2 sm tirqish (gaz)'),('E4','Bolalar xonasi','85 × 210','70 yoki buyurtma 75 × 200'),('E5','Garderob va yotoqxona','85 × 210','70 yoki buyurtma 75 × 200')])+'</div><div><h3>Eslatma</h3>'+ul(["Eshik balandligi toza poldan. Pol 9 sm ko'tariladi: beton poldan ochiqlik 219 sm bo'lishi kerak.","Rang ekranda va qog'ozda boshqacha ko'rinadi. Devorga 50×50 sm namuna surtib, kunduz va kechqurun ko'ring, keyin hamma bo'yoqni bitta partiyada oling.","Laminat ham, kafel ham bitta partiyadan, 10% zaxira bilan."])+'</div></div>')
# materiallar
YD=Y['D'];fm=lambda v:f'{v:,}'.replace(',',' ');q=lambda v:str(int(v) if v==int(v) else v).replace('.',',')
mr=[x for x in YD['mat'] if x[0]!='Mebel'];half=len(mr)//2+1
mt=lambda R:tb(('Material','Miqdor','Brend yoki turi',"Jami, ming so'm"),[(e(n),f'{q(k)} {e(u)}',e(br),fm(t)+('' if s=='f' else '*')) for g,n,k,u,br,p,s,t in R],'xs m')
sheet("Material ro'yxati",'jadval','<div class="c2">'+f'<div>{mt(mr[:half])}</div><div>{mt(mr[half:])}</div></div>'+f"<p><b>Material {fm(YD['m'])} ming so'm, usta haqi {fm(YD['w'])} ming so'm. Jami {fm(int(usd(YD['m']+YD['w'])))} $, 10% zaxira bilan {fm(int(usd(YD['rem'])))} $.</b> Yulduzcha: narx mening taxminim, sotib olishdan oldin tekshiriladi. Mebel, texnika, kotyol, ko'cha eshigi, gaz ishlari va yetkazib berish kirmagan.</p>")
# bosqichlar
ST=[("O'lchov va belgilash","Hamma raqam joyida o'lchandi. Stoyak troynigi balandligi o'lchandi. Ajratilgan elektr quvvati ma'lum.","2"),("Gaz loyihasi","Gaz xizmati kotyol joyi va mo'rini tasdiqladi.","ruxsatnoma"),("Suv, kanalizatsiya, elektr trassasi","Suv bosim ostida sinaldi. Har kabel nomi yozilgan. Hamma devor ruletka bilan rasmga olindi.","7 dan 10 gacha"),("Suvoq","Mayoq bo'yicha, 2 m reyka tagida tirqish 2 mm dan oshmaydi. Burchak 90°.","11 dan 14 gacha"),("Issiq pol va styajka","Quvur bosim ostida turganda quyildi. Hamma xonada bir tekislik.","4, 5"),("Qurish","Styajka namligi laminat uchun o'lchandi. Odatda 28 kun.","5"),("Gidroizolyatsiya va kafel","Dushga suv to'ldirib, 24 soat sinaldi. Plita taqillatib tekshirildi, ichi bo'sh joy yo'q.","4, 11"),("Gipsokarton shift","Spot markazlari chizmaga mos. Kabel uchlari chiqarilgan.","6"),("Shpatlyovka va bo'yoq","Yon chiroq bilan tekshirildi.","15"),("Laminat, eshik, plintus","Devordan 10 mm oraliq. Eshik o'zi ochilib-yopilib ketmaydi.","4, 15"),("Reyka, chiroq, rozetka, santexnika","УЗО test tugmasi bilan tekshirildi. Hamma guruh yoqildi. Suv oqmaydi.","7 dan 14 gacha"),("Topshirish","Kamchiliklar ro'yxati yopildi, yozma kafolat olindi. Shundan keyin oxirgi to'lov.","hammasi")]
sheet("Ish tartibi va qabul qilish",'jadval',tb(('№','Bosqich',"Qabul sharti: shu bajarilmasa, keyingi bosqich va to'lov yo'q",'Varaq','Sana, imzo'),[(i,f'<b>{a}</b>',b,c,'') for i,(a,b,c) in enumerate(ST,1)],'st')+"<p>Usta chizmadan chetga chiqsa, avval sizdan yozma rozilik oladi va o'zgarish shu varaqlarga qo'lda yoziladi.</p>")
# ---- html
N=len(PG)+1
idx=tb(('Varaq','Nomi','Masshtab','Kimga'),[(1,'Umumiy ma\'lumot','','hammaga')]+[(i+2,p[0],p[1],w) for i,(p,w) in enumerate(zip(PG,['hammaga','elektrik, santexnik, mebelchi','styajka, kafel, laminat ustasi','isitish ustasi','shift ustasi, elektrik','elektrik','elektrik','elektrik','santexnik','kafelchi, santexnik','santexnik, elektrik, mebelchi','reyka ustasi, elektrik','reyka ustasi, elektrik',"bo'yoqchi, eshik ustasi",'xarid uchun','sizga va prorabga']))])
cov=f'<div class="cov"><figure><img src="site/img/D_sofa.jpg"><img src="site/img/D_bed.jpg"><img src="site/img/D_bath.jpg"></figure><div>{idx}<h3>Shuni bilib turing</h3>'+ul(["Dizayn ish chizmalari. O'lchamlar reja rasmidan olingan, joyida o'lchanmagan. Ish 2-varaqni joyida tekshirishdan boshlanadi.","Bosma A3, 100% o'lchamda chiqarilsa, masshtab to'g'ri bo'ladi. Shunday bo'lsa ham o'lcham yozuvdan olinadi, chizg'ich bilan emas.","Devor harflari har varaqda bir xil: A yuqori, B o'ng, C past, D chap. Masofa devorga qarab turganda chap burchakdan.","Elektr yuklama, gaz va isitish hisobini shu sohaning malakali ustasi tasdiqlashi kerak. Tashqi devorga tegilmaydi."])+'</div></div>'
PG.insert(0,("Umumiy ma'lumot",'',cov))
css='''@page{size:420mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font:10.5pt/1.42 "Golos Text",Arial,sans-serif;color:#1c2529}section{width:420mm;height:296.5mm;padding:10mm 12mm 0;break-after:page;overflow:hidden;position:relative}.in{height:266mm;overflow:hidden}
.tb{position:absolute;left:12mm;right:12mm;bottom:6mm;height:12mm;border:1.2pt solid #1c2529;display:grid;grid-template-columns:1fr 95mm 32mm 38mm 28mm;align-items:center}.tb>*{padding:0 4mm;height:100%;display:flex;align-items:center;border-left:.8pt solid #1c2529}.tb>*:first-child{border:0;font-size:17pt;font-weight:700}
.two{display:grid;grid-template-columns:158mm 1fr;gap:10mm;height:100%}figure{margin:0}svg{display:block}h3{font-size:12.5pt;margin:4mm 0 1.5mm}h3:first-child{margin-top:0}p{margin:2.5mm 0}ul,ol{margin:2.5mm 0;padding-left:5mm}li{margin:1.1mm 0}
table{border-collapse:collapse;width:100%}th,td{text-align:left;vertical-align:top;padding:1.25mm 3mm 1.25mm 0;border-bottom:.5pt solid #b9bfc2}th{font-weight:600;border-bottom:1pt solid #1c2529}.s{font-size:9.8pt}.xs{font-size:9.6pt}.xs td,.xs th{padding:.95mm 2.5mm .95mm 0}.m td:last-child,.m th:last-child{text-align:right;white-space:nowrap}.st td{padding:3.1mm 3mm 3.1mm 0}.st td:last-child,.st th:last-child{width:62mm}.st td:nth-child(4){white-space:nowrap}
.c2{display:grid;grid-template-columns:1fr 1fr;gap:10mm}.side{display:grid;grid-template-columns:252mm 1fr;gap:10mm}.row{display:flex;gap:4mm;justify-content:center;margin-bottom:1mm}.cuts{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm}.cut b{display:block;margin-bottom:2mm}.cut div{display:grid;grid-template-columns:14mm 1fr;gap:2.5mm;align-items:center;font-size:9pt;line-height:1.15}.cut i{display:block;border:.5pt solid #5b6468;min-height:4mm}
.sw{margin-bottom:7mm;display:grid;grid-template-columns:repeat(7,1fr);gap:5mm;font-size:9.5pt}.sw i{display:block;height:20mm;border:.5pt solid #0003;margin-bottom:1.5mm}.sw b{display:block}.cov{display:grid;grid-template-columns:150mm 1fr;gap:11mm}.cov figure{display:grid;gap:4mm}.cov img{width:150mm;height:85mm;object-fit:cover;display:block}'''
open('ish.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style>'+''.join(f'<section><div class="in">{b}</div><div class="tb"><div>{e(t)}</div><div>Kvartira, 63 m². Premium uslub</div><div>{sc or "&nbsp;"}</div><div>24.12.2026</div><div>{i} / {len(PG)}</div></div></section>' for i,(t,sc,b) in enumerate(PG,1)))
if __name__=='__main__': print('rozetka',TOT,'spot',NSP,'kabel 2.5:',round(C25),'1.5:',round(C15),{k:round(v) for k,v in CL.items()},'varaq',len(PG))
