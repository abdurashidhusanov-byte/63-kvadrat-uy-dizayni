# Miqdorlar modeldagi o'lchamlardan. Narx: ming so'm. f=internetdagi e'londan yoki smetadan, t=taxmin
import json,math
WALL,WET,CEIL,DRYF=162,28,63,43.8
def pan(L,n,gap=.12):
    w=(L-gap*(n+1))/n; return n*(2*(w+1.44)+2*(w+.58))+L
MOLD=math.ceil((pan(5.8,5)+pan(1.6,2)+pan(2.15,2)+pan(2.45,2)+pan(2.98,3)*3+pan(2.23,2)+pan(1.6,1))*1.08)
CORN=math.ceil((7.9+18.9+13+12.2+11)*1.08)
SL=62
r=lambda x:math.ceil(x)
def mat(s,lean=False):   # lean: yotoqxona dushisiz, gipsokarton faqat hol, koridor, vanna, garderobda
    J=lean
    A,B,C,D=[s==k for k in'ABCD'];p=dict(A=0,B=1,C=2,D=3)[s];P=lambda *a:a[p]
    boardM=DRYF+10.5 if A else DRYF; board=r(boardM*(1.12 if B else 1.07)); tm=28.3+(0 if J else 8.35)+(0 if A else 10.5); tile=r(tm*1.1); board+=2*J; GK=33 if J else CEIL; SP_=22 if J else 33; wall=WALL+9*J; nd=1 if J else 2
    L=[]
    def a(g,n,q,u,br,pr,src): L.append([g,n,q,u,br,pr,src,round(q*pr)])
    g='Qora ishlar'
    a(g,'Gips suvoq, 1 sm qalinlik',54,'qop 30 kg','Knauf Rotband',48,'f');a(g,'Shpatlyovka',14,'qop 25 kg','Knauf',60,'t')
    a(g,'Gipsokarton shift, profili bilan',GK,'m²','Knauf (smetangiz asosida)',90,'t');a(g,'Styajka: sement, qum, tola',63,'m²','mahalliy',35,'t')
    a(g,'Dush va vanna gidroizolyatsiyasi',13 if J else 22,'m²','Ceresit yoki shunga teng',35,'t')
    g='Issiq pol va isitish'
    a(g,'Issiq pol quvuri 16×2',290,'m','KAS PEX-b (Turkiya)',7.65,'f');a(g,'Kollektor, 6 yoki 7 chiqishli',1,'dona','Thermotec yoki KAS',374,'f');a(g,'Nasos-aralashtirish uzeli, shkaf',1,"to'plam",'tanlanadi',1800,'t');a(g,'Izolyatsiya va plyonka',32,'m²','mahalliy',30,'t')
    a(g,'Radiator, 2 xona',22,'seksiya','Calorie 500-96 (smetangizda)',75,'f');a(g,'Ikki konturli kotyol',1,'dona','Maxi Therm 16 (smetangizda) yoki Immer 24',5000,'f')
    g='Suv va elektr'
    a(g,'Suv quvuri PPR 25 mm',84,'m','Kalde yoki Pilsa, smeta narxida',17,'f');a(g,'Fitting, kran, kanalizatsiya Ø50 va Ø110',1,"to'plam",'Ostendorf yoki shunga teng',1800,'t')
    a(g,'Kabel 3×2,5 mis',180,'m','Uzkabel ВВГнг-LS',15,'t');a(g,'Kabel 3×1,5 mis',150,'m','Uzkabel ВВГнг-LS',10,'t');a(g,'Shit, avtomat va УЗО',1,"to'plam",'CHINT NXB, УЗО 30 mA',1400,'t');a(g,'Rozetka va viklyuchatel',53,'dona',P('Viko yoki Makel, mat','Schneider yoki Legrand','Viko yoki Makel, oq','Viko yoki Makel, qora mat'),P(45,55,35,40),'f' if C else 't')
    g='Pol va kafel'
    a(g,P('SPC, och eman','Archa naqshli laminat','Laminat 32-klass, eman','Laminat 32-klass, iliq eman'),board,'m²',P('Natisston SPC','Quick-Step 33-klass narxida','Kronospan yoki shunga teng (Europol)','Kronospan yoki shunga teng (Europol)'),P(337.5,295,125,125),'t' if B else 'f')
    a(g,P('Keramogranit 60×120, tosh','Keramogranit 60×120, marmar','Keramogranit 60×120, beton','Keramogranit 60×120, marmar'),tile-((5 if J else 10) if C else 0),'m²',P('Angren','Tashkent kafel','Orient Ceramic','Angren yoki shunga teng, polirovka'),P(120,133,73.2,110),'f')
    if C:a(g,'Yashil vertikal kafel, dush devori',5 if J else 10,'m²','mahalliy yoki import',130,'t')
    a(g,'Kafel yelimi, issiq polga mos',r(tile*6/25),'qop 25 kg','Knauf yoki Ceresit, C2',75,'t');a(g,'Plintus',46*1.08//1,'m',P('yashirin yoki MDF','oq MDF, 12 sm','oq PVX yoki MDF','MDF'),P(35,45,18,25),'t')
    g='Devor va shift'
    buck=dict(A=6,B=6,C=2,D=6)[s];a(g,"Bo'yoq, "+("shift uchun" if C else "devor va shift"),buck,'chelak 7,5 l','Marshall Export Mat',570,'f')
    if A:a(g,'Eman rangli MDF panel',10,'m²','mahalliy MDF',300,'t')
    if B:a(g,'Devor moldingi',MOLD,'m','poliuretan yoki polistirol',14,'t');a(g,'Shift karnizi',CORN,'m','poliuretan yoki polistirol',30,'t')
    if C:a(g,'Bir tusli flizelin oboy 1,06×10',15,'rulon','Master Screw System sotadigan "Ottocento"',180,'f');a(g,'Naqshli oboy 1,06×10',4,'rulon','Erismann yoki shunga teng',300,'t')
    if D:a(g,"Yong'oq rangli MDF reyka 40×16×2780",41 if J else SL,'dona','mahalliy MDF',59,'f')
    a(g,'Ichki eshik',4,'dona',P('MDF, silliq oq','MDF, ramkali krem',"ekoshpon, oq","MDF ekoshpon"),P(1056,1300,650,850),'t' if B or C else 'f')
    g="Yorug'lik va santexnika"
    a(g,'Spot 7 Vt',SP_,'dona','CRI 90, 3000 K',45,'t');a(g,'Lyustra va osma chiroq',5,'dona',P('halqa LED','sharli, latun','abajur va plafon','halqa LED, latun rang'),P(900,1300,400,400 if J else 650),'t');a(g,'LED lenta, blok, profil',P(16,8,8,16),'m','24 V',45,'t')
    a(g,'Osma unitaz va installyatsiya',1,"to'plam",P('Geberit Duofix va unitaz','Grohe to\'plami','nomsiz 4 tasi 1 da','nomsiz 4 tasi 1 da, latun tugma'),P(3600,7340,1170,1500),'f' if B or C else 't')
    a(g,'Dush oynasi',nd,"to'plam",P('qora profil','latun profil','qora profil','latun rang profil'),P(2800,3500,2000,2400),'t');a(g,'Rakovina, tumba va oyna',1,"to'plam",'buyurtma',P(3000,4200,1900,2400),'t');a(g,'Smesitel va dush ustuni',2+nd,'dona',P('qora mat','mat latun','qora mat','latun rang'),P(750,1100,450,600),'t')
    g='Mebel'
    a(g,'Oshxona',4,'pogon metr',P('MDF plyonka','MDF kraska, ramkali','LDSP','MDF plyonka, yong\'oq'),P(4000,7200,3500,3700),'f');a(g,'Shkaflar, garderob, TV javon',21.7,'m²',P('LDSP, tutqichsiz','MDF ramkali fasad','LDSP, oq','LDSP, yong\'oq va krem'),P(1250,1700,1170,1170),'f' if C or D else 't')
    a(g,'Burchak divan',1,'dona','mahalliy ishlab chiqaruvchi',P(6300,7700,3300,3700),'f');a(g,'Karavot 160×200, matras bilan',1,'dona','mahalliy ishlab chiqaruvchi',P(5000,6500,3200,3800),'t');a(g,'Bolalar karavoti, matras bilan',2,'dona','LDSP',P(2200,2600,1700,1800),'t')
    a(g,'Stollar va 10 stul',1,"to'plam",'mahalliy',P(8000,11000,5000,6000),'t');a(g,'Tumba, parda, gilam, yozuv stoli',1,"to'plam",'mahalliy',P(8000,11000,5000,6000),'t')
    pts=44+SP_+9+9;w=[]
    def l(n,q,u,lo,hi,pr,src='f'): w.append([n,q,u,lo,hi,pr,src,round(q*pr)])
    l('Suvoq, mayoq bilan',WALL+WET,'m²',35,115,60);l("Shpatlyovka "+('oboy ostiga' if C else "bo'yoq ostiga"),wall,'m²',*((45,75,45) if C else (66,110,70)))
    if C:l('Oboy yopishtirish',wall,'m²',25,45,30);l("Shiftni shpatlyovka va bo'yash",CEIL,'m²',91,155,95)
    else:l("Devorni bo'yash",wall,'m²',25,45,30);l("Shiftni shpatlyovka va bo'yash",CEIL,'m²',91,155,95)
    l('Gipsokarton shift',GK,'m²',114,120,114);l('Styajka',63,'m²',84,100,84);l("Kafel, 60×120 katta plita",r(tm),'m²',40,255,130);l(P('SPC yotqizish','Archa laminat yotqizish','Laminat yotqizish','Laminat yotqizish'),r(boardM+1.4*J),'m²',35,75,P(45,75,40,40))
    l("Issiq pol quvuri va kollektor",30,'m²',40,70,50,'t');l('Elektr nuqta',pts,'nuqta',50,70,55);l("Shit yig'ish",1,'dona',250,1000,600)
    l('Suv va kanalizatsiya quvuri',100,'m',35,45,38);l("Osma unitaz o'rnatish",1,'dona',550,700,550);l("Dush o'rnatish",nd,'dona',1600,2000,1600);l('Rakovina va smesitellar',1,"to'plam",*((710,950,710) if J else (870,1100,870)));l("Kotyol va radiator",1,"to'plam",1700,2500,1900)
    l("Eshik o'rnatish",4,'dona',150,250,180,'t')
    if B:l('Molding va karniz',MOLD+CORN,'m',15,30,20,'t')
    if D:l('MDF reyka',6 if J else 9,'m²',80,150,100,'t')
    if A:l('MDF panel',10,'m²',80,150,100,'t')
    m1=sum(x[7] for x in L if x[0]!='Mebel');mb=sum(x[7] for x in L if x[0]=='Mebel');wk=sum(x[7] for x in w)
    lo=sum(x[1]*x[3] for x in w);hi=sum(x[1]*x[4] for x in w)
    return dict(mat=L,work=w,m=m1,f=mb,w=wk,lo=round(lo),hi=round(hi),res=round((m1+wk)*.1),rem=round((m1+wk)*1.1),tot=round((m1+wk)*1.1+mb),tshare=round(100*sum(x[7] for x in L+w if x[6]=='t')/(m1+mb+wk)))
X={s:mat(s) for s in'ABCD'};Y={s:mat(s,True) for s in'ABCD'};USD=12071.14;usd=lambda v:round(v*1000/USD,-2);json.dump(X,open('cost.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for T in(X,Y):
        for s,x in T.items(): print(s,x['m'],x['w'],x['rem'],usd(x['m']),usd(x['w']),usd(x['m']+x['w']),usd(x['rem']),'mebel',usd(x['f']),x['tshare'])
    print(MOLD,CORN)
