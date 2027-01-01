"""bert.py — BERT türü modelleri tarayıcı için ONNX int8'e çevirir.
Kullanım: python bert.py [ad …]   (ad verilmezse hepsi; kaynak: indirilen/{ad}/, Hugging Face'teki dosyalar)
  berturk        dbmdz/bert-base-turkish-cased (MIT): metinden sözcük tahmin ederek eğitilmiş özgün model
  berturk-tumce  emrecan/bert-base-turkish-cased-mean-nli-stsb-tr (Apache 2.0): BERTurk'ün tümce benzerliğiyle eğitilmiş hâli
  cosmos-bert         ytu-ce-cosmos/turkish-base-bert-uncased (MIT): özgün model, küçük harfle çalışır
  cosmos-modernbert   ytu-ce-cosmos/modernbert-tr-embed (Apache 2.0): tümce benzerliğiyle eğitilmiş model; onnx/model_quantized.onnx → hazir.onnx
Çıktı (bu klasöre): {ad}-{n}.bin (GitHub'ın dosya sınırı için 40 MB'lık parçalar), {ad}-sozcuk.txt, modeller.json.
esik: aynı düşünce sayılan en düşük benzerlik; küçük bir örnek tümce kümesiyle seçilmiş geçici değerdir, gerçek yanıtlarla yeniden belirlenir."""
import json
import sys
from pathlib import Path

import torch
from onnxruntime.quantization import QuantType, quantize_dynamic
from transformers import AutoModel

KOK = Path(__file__).parent
CIKTI, PARCA = KOK, 40_000_000
ESIK = {'berturk': 0.83, 'berturk-tumce': 0.38, 'cosmos-bert': 0.83, 'cosmos-modernbert': 0.82}
KUCUK = {'cosmos-bert'}   # büyük harf tanımayan sözlük


class Govde(torch.nn.Module):
    def __init__(self, m):
        super().__init__()
        self.m = m

    def forward(self, input_ids, attention_mask):
        return self.m(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state


def onnx_int8(kaynak):
    m = Govde(AutoModel.from_pretrained(kaynak, attn_implementation='eager').eval())
    ornek = torch.ones(2, 8, dtype=torch.long)
    tam, kucuk = kaynak / 'tam.onnx', kaynak / 'int8.onnx'
    boy = {0: 'n', 1: 'boy'}
    torch.onnx.export(m, (ornek, ornek), str(tam), input_names=['input_ids', 'attention_mask'], output_names=['last_hidden_state'],
                      dynamic_axes={a: boy for a in ('input_ids', 'attention_mask', 'last_hidden_state')}, opset_version=17, dynamo=False)
    # reduce_range: 8 bitlik çarpımlar VNNI'siz işlemcide ve WebAssembly'de taşmaz
    quantize_dynamic(str(tam), str(kucuk), weight_type=QuantType.QInt8, per_channel=True, reduce_range=True)
    tam.unlink()
    veri = kucuk.read_bytes()
    kucuk.unlink()
    return veri


def cevir(ad):
    kaynak, parcalar = KOK / 'indirilen' / ad, []
    hazir = kaynak / 'hazir.onnx'      # yayımlayanın kendi int8 ONNX'i varsa o kullanılır
    veri = hazir.read_bytes() if hazir.exists() else onnx_int8(kaynak)
    for i in range(0, len(veri), PARCA):
        parcalar.append(f'{ad}-{len(parcalar) + 1}.bin')
        (CIKTI / parcalar[-1]).write_bytes(veri[i:i + PARCA])
    if (kaynak / 'vocab.txt').exists():
        sozcuk = (kaynak / 'vocab.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')
    else:
        d = json.loads((kaynak / 'tokenizer.json').read_text(encoding='utf-8'))
        no = d['model']['vocab'] | {t['content']: t['id'] for t in d['added_tokens']}
        sozcuk = [''] * (max(no.values()) + 1)
        for s, i in no.items():
            sozcuk[i] = s
    (CIKTI / f'{ad}-sozcuk.txt').write_text('\n'.join(sozcuk) + '\n', encoding='utf-8', newline='\n')
    print(ad, len(parcalar), 'parça', len(veri), 'bayt')
    return {'tur': 'bert', 'sozcuk': f'{ad}-sozcuk.txt', 'parcalar': parcalar, 'bayt': len(veri), 'esik': ESIK[ad], **({'kucuk': True} if ad in KUCUK else {})}


yol = CIKTI / 'modeller.json'
bilgi = json.loads(yol.read_text(encoding='utf-8')) if yol.exists() else {}
bilgi['bilge'] = {'tur': 'yerel', 'adres': 'http://127.0.0.1:8765', 'esik': 0.6}   # yerel/bilge.ps1
bilgi['fasttext'] = {'sozcuk': 'fasttext-sozcuk.txt', 'genis': 'genis-sozcuk.txt'}
for ad in sys.argv[1:] or ESIK:
    for eski in CIKTI.glob(f'{ad}-[0-9]*.bin'):
        eski.unlink()
    bilgi[ad] = cevir(ad)
yol.write_text(json.dumps(bilgi, indent=2) + '\n', encoding='utf-8', newline='\n')
