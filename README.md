# 63-kvadrat-uy-dizayni

63 m² kvartira uchun dizayn loyihasi: minimalizm, neoklassika va budjetli (oboyli) uslublar.

| Fayl | Vazifasi |
|---|---|
| `svg/` | o'lchamlar, issiq pol, suv, yoritish va rozetka chizmalari |
| `render/` | 3D rasmlar (A minimalizm, B neoklassika, C budjetli) |
| `site/index.html` | loyiha sahifasi, rasmlarni `site/img/` dan oladi |
| `scene.py`, `lib.py` | 3D model (Blender `bpy`) |
| `tex.py` | teksturalarni `tex/` ga yaratadi |
| `draw.py`, `content.py`, `build.py` | chizmalar, matnlar, sahifa va A3 albom |

Qayta yig'ish:

    pip install bpy numpy pillow
    python3 tex.py && python3 draw.py
    bash final.sh
    mkdir -p site/img && cp render/*.jpg site/img/
    python3 build.py

O'lchamlar rasmdan hisoblangan, ishdan oldin joyida o'lchash kerak.

## Tayyor fayllar

- `kvartira-63m2-albom.pdf`: 46 betlik A3 albom
- `ish-chizmalari-premium.pdf`: Premium uslub uchun 17 varaq ish chizmasi, A3, 1:50, 1:25 va 1:20 (`python3 ish.py`, keyin `node ishpdf.js`)
- `jpeg/`: har uslub bitta rasmda
- `site/index.html`: tugmali sahifa
- `cost.py`: material va usta haqi hisobi; `empty.sh`: mebelsiz ko'rinish; `sinov.js`: sahifa tekshiruvi
