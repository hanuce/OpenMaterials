"""genis.py — İlgisiz Sözcükler Görevinde sözcük tanımak için geniş liste (yalnız sözcük, vektör yok): cc.tr.300.vec (Grave ve diğ., 2018; CC BY-SA 3.0).
Kullanım: python genis.py indirilen/cc.tr.300.ilk120bin.vec · fasttext.py'den sonra çalışır. Çıktı: genis-sozcuk.txt (40.000'lik listede olmayanlar)"""
import re
import sys
from pathlib import Path

CIKTI = Path(__file__).parent
UYGUN = re.compile(r'^[a-zçğıöşüâîû]{2,20}$')
var = set((CIKTI / 'fasttext-sozcuk.txt').read_text(encoding='utf-8').split())
yeni = {}
with open(sys.argv[1], encoding='utf-8') as f:
    next(f)
    for s in f:
        ad = s.partition(' ')[0].replace('I', 'ı').replace('İ', 'i').lower()
        if UYGUN.match(ad) and ad not in var:
            yeni[ad] = 1
(CIKTI / 'genis-sozcuk.txt').write_text('\n'.join(yeni) + '\n', encoding='utf-8', newline='\n')
print(len(yeni), 'sözcük')
