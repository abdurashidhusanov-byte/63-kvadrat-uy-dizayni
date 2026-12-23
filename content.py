STY=dict(A=dict(n='Minimalizm',d="Iliq oq devor, och eman va qora metall. Fasadlar tutqichsiz, buyumlar kam, shuning uchun 63 m² kengroq ko'rinadi.",
 m=[('#ece7de','Devor','yuviladigan mat bo\'yoq, iliq oq'),('#d0b08a','Aksent','eman shponli yoki MDF panel, divan orqasida'),('#d9bd97','Pol','och eman, issiq polga mos SPC yoki kvars-vinil'),('#b5ada2','Vanna','bej va kulrang mat keramogranit 60×120'),('#c4b9a8','Oshxona','bej mat fasad, travertin naqshli stoleshnitsa'),('#22211f','Metall','qora mat: smesitel, tutqich, trek')],
 l="Stol ustida halqa lyustra, TV tomonda trek, chap devorda yashirin LED chiziq."),
 B=dict(n='Neoklassika',d="Devorda sodda moldinglar, kulrang-yashil aksent, latun va marmar. Rozetka, tilla naqsh yo'q: shuning uchun og'ir emas.",
 m=[('#e3ddd2','Devor','krem bo\'yoq, poliuretan molding va karniz'),('#a9b0a8','Aksent','kulrang-yashil devor, divan va karavot orqasida'),('#a07c58','Pol','archa (yolochka) naqshli eman, issiq polga mos'),('#eceae6','Vanna','marmar naqshli keramogranit 60×120, dushda oq metro kafel'),('#7b8a86','Oshxona','pastki ramkali fasad kulrang-yashil, tepasi krem'),('#b08d57','Metall','mat latun: smesitel, tutqich, lyustra')],
 l="Holda ikkita sharli lyustra, yotoqda bitta, tumba ustida abajurli lampa."),
 C=dict(n='Budjetli, oboyli',d="Hamma xonada mato teksturali oboy, naqsh faqat bitta devorda. Mebel oddiy oq LDSP, rang esa yostiq va stullarda.",
 m=[('#e9e4d9','Devor','mato teksturali flizelin oboy'),('#dcd5c4','Aksent','holda barg naqshli, yotoqda yelpig\'ich naqshli oboy'),('#b9966c','Pol','issiq polga mos laminat, 33-klass'),('#7f917e','Vanna','dushda yashil vertikal kafel, qolgani kulrang'),('#93a08f','Oshxona','pastki fasad yashil, tepasi oq, yog\'och rangli stoleshnitsa'),('#2a2a29','Metall','qora oddiy furnitura')],
 l="Stol ustida mato abajur, qolgan xonalarda yassi LED plafon."))
STY=dict(D=dict(n='Premium, arzon yechim',d="Yong'oq rangli reyka, marmar naqshli kafel va mat latun. Qimmat ko'rinadi, chunki yaxshi material faqat ko'z tushadigan joyda: divan va karavot orqasida, oshxona pastida, vannada. Qolgan hammasi oddiy.",
 m=[('#ddd3c5','Devor',"bo'yoq, iliq qum rangi"),('#4b2e20','Aksent',"yong'oq rangli MDF reyka, divan orqasi va karavot yonida"),('#c79c6c','Pol','iliq eman laminat, 32-klass, issiq polga mos'),('#efece7','Vanna','oq marmar naqshli keramogranit 60×120'),('#6a432e','Oshxona',"pastki fasad yong'oq, tepasi krem"),('#b08d57','Metall','latun rangli smesitel, tutqich, chiroq')],
 l="Shift chetida yashirin LED chiziq, halqa lyustra, karavot yonida osma chiroq. Yorug'lik bu uslubda materialdan ham ko'proq ish qiladi."),**STY)
RM=[('sofa','Hol, divan qismi',"Burchak divan 2,34 m. O'tirgan joydan ekrangacha taxminan 1,7 m, 50 dyuym yetarli."),
('dining','Hol, ovqatlanish qismi',"6 kishilik stol 160×90. Kolonna ikki yonidagi javon bilan holni ikkiga bo'ladi."),
('tv','Kolonna va televizor',"Kolonna yashirilmadi, mebelga aylandi: bir tomoni TV, ikkinchi tomoni kitob javoni."),
('kitchen','Oshxona',"G shaklida, shiftgacha. Kotyol o'ng burchakdagi shkaf ichida, muzlatkich eshik yonida."),
('bed','Katta yotoqxona',"Karavot 160×200, deraza oldida zich parda. Garderob shu xonaga ochiq."),
('dress','Garderob va dush',"Chapda 2,6 m shkaf, oxirida shisha eshikli dush 92×146."),
('kid','Bolalar xonasi',"Ikkita karavot 90×200, tortmalari bilan. Umumiy stol deraza tagida, ikki tomonda shkaf."),
('bath','Vanna',"Dush 90×100, osma unitaz, rakovina tagida tortma. Unitaz ustida shkaf."),
('hall','Koridor',"Shiftgacha shkaf, o'tirgich va ilgich. Bo'yi baravar oyna qarshi devorda.")]
FUR=[('Koridor',"Shkaf 134×50×262, o'tirgichli ilgich 66×42, oyna 60×170"),('Hol',"Stol 160×90 va 6 stul, burchak divan 234×152, TV javon 166×62, jurnal stoli Ø64, gilamlar 196×210 va 270×163"),
('Oshxona',"Pastki qator 245 va 158 sm, chuqurligi 60; tepa shkaf 35 sm; stol 117×70 va 4 stul; muzlatkich 60; idish yuvgich 45 yoki 60; kir mashina 60"),
('Katta yotoqxona',"Karavot 160×200, 2 tumba 44, pardoz stoli 92×37, TV tumba 170×29"),('Garderob',"Ochiq shkaf 263×55, 4 bo'lim: 2 ta ilgichli, 2 ta tokchali"),
('Bolalar xonasi',"2 karavot 90×200, stol 116×50 va 2 stul, 2 shkaf 110×47×250"),('Vanna',"Rakovina tumbasi 73×46, osma unitaz, unitaz ustida shkaf 70×20")]
QS=[("Yotoqxona dushini baribir qoldirasizmi?","U yerga suv ham, kanalizatsiya ham bormagan. Rasmda faqat vannada shaxta ko'rinadi. Dushdan u yergacha 11 m, bunga 33 sm nishab kerak, pol ostiga sig'maydi. Yaqinda stoyak bo'lmasa, nasos (sololift) qo'yiladi yoki dushdan voz kechiladi. Tavsiyam: qilmang."),
("Uy nechanchi qavatda, ostida kim yashaydi?","Dush pastdagi qo'shnining yashash xonasi ustiga tushishi mumkin. Buning uchun ruxsat va ikki qavat gidroizolyatsiya masalasi bor."),
("63 m² ga balkon kiradimi va shift balandligi qancha?","Smetadagi 62,81 m² ni balkonsiz deb oldim. Kirsa, hamma xona mos ravishda kichrayadi. Shiftni 2,70 m deb oldim."),
("Issiq pol individual kotyoldan ishlaydimi?","Smetada ikki konturli 16 kVt kotyol bor, shunga asosladim. Markaziy isitishga suvli issiq pol ulash odatda taqiqlanadi."),
("Pol qancha ko'tarilishi mumkin?","Issiq pol uchun 7 dan 9 sm gacha qatlam kerak. Yotoqxonalarda ham shuncha styajka quyiladi, aks holda eshikda zina chiqadi."),
("Bolalar nechta, yoshi va jinsi?","Hozir ikki bola uchun neytral ranglarda chizdim."),
("12 000 $ budjetga kotyol va eshiklar ham kiradimi?","Hisobda ikkalasi ham bor, birga taxminan 700 $. Alohida olsangiz, shuncha bo'shaydi.")]
FIX=[("Oxirgi jami 617 207 so'm kam","80 560 900 + 3 500 000 + 805 609 + 6 444 872 = 91 311 381 bo'ladi, qog'ozda 90 694 174 yozilgan."),
("Rakovina narxi ikki xil","1 dona 1 150 000 so'm, jami esa 800 000 so'm."),
("Shpatlyovka ikki qatlamga yetmaydi","275 m² × 2 × 4 100 = 2 255 000, qog'ozda 1 850 000."),
("Kabel turi noto'g'ri","АВВГ alyuminiy kabel, mis emas. Yerga ulash simi ham yo'q. Rozetkaga ВВГнг-LS 3×2,5, svetga 3×1,5 so'rang."),
("Plintus maydon bo'yicha olingan","62,81 metr yozilgan. Quruq xonalarda eshiklarni chiqarib, taxminan 46 m kerak."),
("Kafel yelimi hisobi mos emas","52 m² × 7,1 = 369 kg, qog'ozda 241 kg. Kafelning o'zi esa 41 m² olingan."),
("Issiq pol umuman kiritilmagan","Quvur, kollektor, izolyatsiya va styajka yo'q. Spotlar, gidroizolyatsiya va УЗО ham yo'q."),]

DIF=[('Umumiy taassurot',dict(D="To'q yog'och, marmar, latun. Mehmonxonaga o'xshaydi",A="Yorug', tinch, buyumi kam",B="Klassik, bayramona, moldingli",C="Yorug', oddiy, uy havosi")),
('Devor',dict(D="Bo'yoq va ikki joyda reyka",A="Bo'yoq va eman panel",B="Bo'yoq, molding, karniz",C="Oboy")),
('Pol',dict(D="Laminat, oshxona kafel",A="SPC, oshxonada ham",B="Archa laminat, oshxona kafel",C="Laminat, oshxona kafel")),
('Kuchli tomoni',dict(D="Pulga nisbatan eng qimmat ko'rinishi",A="Xona eng keng ko'rinadi, tozalash oson",B="Uzoq vaqt eskirmaydi",C="Eng arzon, devor nuqsonini yashiradi")),
('Zaif tomoni',dict(D="Reykada chang ko'rinadi, to'q rang yaxshi yorug'lik talab qiladi",A="Devor juda tekis bo'lishi shart, xato darrov ko'rinadi",B="Eng qimmat, ustaga eng ko'p bog'liq",C="Oboy choki 7-10 yilda yangilanadi")),
('Usta mahorati',dict(D="O'rta",A="Yuqori",B="Eng yuqori",C="Oddiy"))]
SAVE=[("Yotoqxona dushi olib tashlanadi","Eng katta tejash. Kanalizatsiya muammosi ham yo'qoladi, garderob kattalashadi. Rasmlarda dush hali turibdi."),
("Gipsokarton shift faqat hol, koridor, vanna va garderobda","Oshxona va yotoqxonalarda shift shpatlyovka qilinib bo'yaladi. Spot 33 emas, 22 dona."),
("Reyka faqat divan orqasida, lyustralar soddaroq","Bu faqat \"Premium, arzon yechim\" uchun. Karavot orqasi to'qroq bo'yoq bilan ajratiladi."),
("Bularda tejamang","Gidroizolyatsiya, issiq pol quvuri, mis kabel va УЗО. Hammasi pol va devor ichida qoladi, keyin buzib tuzatiladi.")]
ENG=[("Kabel","Uzkabel ВВГнг-LS, mis","Rozetkaga 3×2,5 (180 m), svetga 3×1,5 (150 m). Elektr plita bo'lsa, unga alohida 3×6. Smetadagi АВВГ belgisi alyuminiy degani, almashtiring."),
("Avtomat va УЗО","CHINT NXB (smetangizda ham bor), qimmatrog'i Schneider","Nam joylar УЗО 30 mA orqali. Pech, kir mashina, idish yuvgich, kotyol va konditsioner uchun alohida avtomat."),
("Rozetka, viklyuchatel","Viko yoki Makel. Neoklassikaga Schneider yoki Legrand","53 dona, hammasi bitta seriyadan."),
("Suv quvuri","PPR Kalde yoki Pilsa, issiq suvga armaturali","25 mm, 84 m. Suvoqdan oldin bosim bilan sinab, rasmga olib qo'ying."),
("Kanalizatsiya","Ostendorf yoki shunga teng","Unitazga Ø110, qolganiga Ø50. Metrga 2 dan 3 sm gacha nishab."),
("Issiq pol","KAS PEX-b yoki Valtec 16×2","290 m, 6 kontur. Har bir kontur ulanmagan bitta quvur bo'lsin."),
("Unitaz moduli","Geberit yoki Grohe. Arzoni: nomsiz 4 tasi 1 da","Hisobda arzoni olingan. Modul devor ichida qoladi, qo'shimcha pul chiqsa, birinchi shuni yaxshilang.")]
CREW=["Elektrik va santexnikni bitta umumiy ustaga emas, alohida mutaxassisga bering.","Tugagan bitta ishini borib ko'ring, oldingi mijozi bilan gaplashing.","Pulni bosqichma-bosqich bering: quvur va kabel sinovdan o'tgach, suvoqdan keyin, oxirgisi topshirganda.","Suvoqdan oldin hamma devorni ruletka bilan rasmga oling.","Yozma kafolat oling, kamida 1 yil."]
DU=[("Dush, kafel, oyna, smesitel va ish haqi","6,2 mln","6,2 mln"),("Issiq va sovuq suv, 11 m chiqarish quvuri","1,8 mln","1,8 mln"),("Nasos (Sololift WC-3 turi)","kerak emas","7,8 mln"),("Qo'shiladi","8 mln, 670 $","15,8 mln, 1 300 $")]
EM=dict(sofa=("Hol, divan tomoni","Aksent devor va shift yorug'ligi ta'mir vaqtida tayyor bo'ladi."),dining=("Hol, kirish tomondan","Kolonna ochiq turibdi. Keyin ikki yoniga javon qo'yiladi."),kitchen=("Oshxona","Suv, gaz va rozetka nuqtalari mebel chizmasi bo'yicha oldindan chiqariladi."),bed=("Katta yotoqxona","Radiator deraza tagida, karavot devori tayyor."),kid=("Bolalar xonasi","Radiator bor, issiq pol yo'q."),top=("Umumiy ko'rinish","Mebelsiz holat tepadan."))
SRC=[("service-eco.uz, usta narxlari","https://service-eco.uz/remont-kvartir/"),("service-eco.uz, styajka","https://service-eco.uz/remont-kvartir/otdelochnye-raboty/styazhka-pola/"),("service-eco.uz, unitaz o'rnatish","https://service-eco.uz/santehnik/ustanovka-unitaza/"),("ustabor.uz, 2026 remont","https://www.ustabor.uz/ru/blog/remont-kvartiry-i-doma-v-tashkente-2026-ceny-za-m-vidy-rabot-i-smety"),("ustabor.uz, santexnik","https://www.ustabor.uz/uz/blog/2026-yilda-toshkentda-santexnik-chaqirish-narxi-haqiqiy-narxlar-va-xizmatlar-tahlili"),("ustabor.uz, elektrik","https://www.ustabor.uz/ru/blog/uslugi-elektrika-v-tashkente-chto-vhodit-opisanie-ceny"),("OLX, Toshkent viloyati ustalari","https://www.olx.uz/oz/uslugi/stroitelstvo-otdelka-remont/stroitelnye-uslugi/toshkent-oblast/q-aboy/"),("Europol, laminat","https://europol.uz/en/laminat-narxi"),("Natisston SPC","https://glotr.uz/laminat-spc-natisston-gaula-p-958999/"),("Keramogranit, glotr.uz","https://glotr.uz/kafeli-v-tashkente/?d488=3618"),("Orient Ceramic","https://glotr.uz/showcase/orient-ceramic-39060/"),("Rotband","https://stroyka.uz/offer/klei-knauf-rotband"),("Issiq pol quvuri KAS","https://glotr.uz/truba-dlya-teplogo-pola-f16-kas-pex-b-iz-sshitogo-polietilena-turtsiya-p-605598/"),("Kollektorlar","https://www.prom.uz/section/kollektory/"),("Marshall bo'yoq","https://www.prom.uz/ads/vodoemulsionnaya-matovaya-kraska-marshall-export-mat-75l/"),("Flizelin oboy","https://stroyka.uz/offer/vinilovye-oboi-na-flizelinovoi-osnove-polumoyushhiesya-106-10-m-obemnye-ottocento"),("MDF reyka","https://glotr.uz/potolochnie-i-nastennie-reyki-iz-mdf-p-533531/"),("Mis kabel","https://schetchik.uz/product/vvgnga-ls-3kh25ok-1/"),("Eshiklar","https://www.prom.uz/tags/dveri-iz-mdf/"),("Installyatsiya","https://www.prom.uz/section/installyatsionnye-sistemy/"),("Oshxona, mebelroom.uz","https://mebelroom.uz/kuhni-na-zakaz/"),("Oshxona, smebel.uz","https://smebel.uz/kuhni/kuhni-iz-ldsp"),("Shkaflar","https://service-eco.uz/mebel-na-zakaz/shkafy/kupe/"),("Divanlar","https://www.prom.uz/tags/uglovye-divany/")]
