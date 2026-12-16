# EduSpace — Python + Flask

EduSpace — premium ko‘rinishdagi o‘quv platformasi. Backend Python (Flask) tilida yozilgan.

## Ishga tushirish (Windows)
1. Kompyuteringizda Python 3.10 yoki undan yangi versiya o‘rnatilgan bo‘lsin.
2. VS Code terminalini oching va loyiha papkasiga kiring.
3. Virtual muhit yarating (ixtiyoriy, lekin tavsiya etiladi):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
4. Flask kutubxonasini o‘rnating:
   ```bash
   pip install -r requirements.txt
   ```
5. Dasturni ishga tushiring:
   ```bash
   python app.py
   ```
6. Brauzerda `http://127.0.0.1:5000` manzilini oching.

## Funksiyalar
- Dashboard va o‘quv statistikasi
- 3 ta kurs, har birida 6 tadan dars
- Darslarni yakunlash va progressni hisoblash
- 5 savolli test, natijani hisoblash
- Kurs qidirish va kategoriya bo‘yicha filtrlash
- Natijalarni JSON faylda saqlash (`data/progress.json`)
- Telefon va kompyuterga mos dizayn
- Light / dark rejim

## Papkalar
```text
EduSpace_Python/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── progress.json  (birinchi ishga tushishda yaratiladi)
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── courses.html
│   ├── lesson.html
│   ├── practice.html
│   └── progress.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Texnologiyalar
- Python 3
- Flask
- JSON (ma’lumotlarni saqlash)
- HTML/CSS (brauzerdagi interfeys)
- JavaScript (dark mode va mobil menyu)

**Izoh:** Loyiha Python backend bilan ishlaydigan web ilova. Veb-sahifa ko‘rinishi uchun HTML/CSS ishlatiladi, barcha asosiy logika Python/Flask ichida.
