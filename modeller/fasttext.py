"""fasttext.py — Sözcük tanımak için en sık 40.000 Türkçe sözcük (yalnız sözcük, vektör yok): cc.tr.300.vec (Grave ve diğ., 2018; CC BY-SA 3.0).
Kullanım: python fasttext.py indirilen/cc.tr.300.ilk120bin.vec · dosya sıklık sırasındadır. Çıktı: fasttext-sozcuk.txt"""
import re
import sys
from pathlib import Path

ADET = 40_000
CIKTI = Path(__file__).parent
UYGUN = re.compile(r'^[a-zçğıöşüâîû]{2,20}$')

sozcuk = []
with open(sys.argv[1], encoding='utf-8') as f:
    next(f)
    for s in f:
        ad = s.partition(' ')[0]
        if UYGUN.match(ad):
            sozcuk.append(ad)
            if len(sozcuk) == ADET:
                break
(CIKTI / 'fasttext-sozcuk.txt').write_text('\n'.join(sozcuk) + '\n', encoding='utf-8', newline='\n')
print(len(sozcuk), 'sözcük')
