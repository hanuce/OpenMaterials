# OpenMaterials

[hanuce.com](https://hanuce.com)'un açık eğitim malzemeleri: yapay zekâ derslerinin Jupyter defterleri ve tarayıcıda çalışan Türkçe dil modelleri.

## İçindekiler

| Klasör | İçerik |
|---|---|
| [`VeriYZ/`](VeriYZ) | Veri Bilimi ve Yapay Zekâ müfredatının 83 Jupyter defteri |
| [`VeriYZ/veri/`](VeriYZ/veri) | Defterlerin indirdiği ses ve fotoğraf dosyaları |
| [`modeller/`](modeller) | Tarayıcıda çalışan Türkçe BERT modelleri, sözcük listeleri ve bunları üreten betikler |

## Dersler

Derslerin açıklamalı hâli sitededir: [hanuce.com → Yığın → Veri Bilimi ve YZ](https://hanuce.com/#/yigin?konu=Veri%20Bilimi%20ve%20YZ). Dosya adındaki harf bölümü gösterir:

| Kod | Bölüm | Kod | Bölüm |
|:-:|---|:-:|---|
| A | Algoritmalar | S | Ses |
| V | Veri ve istatistik | H | Sağlık |
| M | Makine öğrenmesi | N | Dil |
| D | Derin öğrenme | L | Dil modelleri |
| G | Görüntü | U | Projeyi tamamlama |

**Colab'da açmak:** Derste "Colab'da aç" düğmesine basılır ya da şu adresin sonuna defterin adı yazılır:

```
https://colab.research.google.com/github/hanuce/OpenMaterials/blob/main/VeriYZ/VeriYZ-M01-DogrusalRegresyon.ipynb
```

**Bilgisayarda açmak:** Defter indirilir, VS Code ya da JupyterLab ile açılır. Hücreler yukarıdan aşağıya sırayla çalıştırılır. Gereken kütüphaneleri defterin kendisi kurar ya da başında yazar.

Defterler sitedeki derslerden otomatik üretilir. Yanlış gördüğünüz yeri [Issues](https://github.com/hanuce/OpenMaterials/issues) bölümüne yazabilirsiniz.

## Modeller

Türkçe metinlerin anlamca benzerliğini **tarayıcının içinde**, metni hiçbir sunucuya göndermeden hesaplamak için hazırlandı. Hepsi [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/) ile açılır.

| Ad | Özgün model | Boyut | Lisans |
|---|---|--:|---|
| `berturk` | dbmdz/bert-base-turkish-cased | 111 MB | MIT |
| `berturk-tumce` | emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 111 MB | Apache 2.0 |
| `cosmos-bert` | ytu-ce-cosmos/turkish-base-bert-uncased | 111 MB | MIT |
| `cosmos-modernbert` | ytu-ce-cosmos/modernbert-tr-embed | 150 MB | Apache 2.0 |

**Hangisi daha isabetli?** İnsanların 0-5 arası puanladığı 345 Türkçe cümle çiftinde ([stsb-mt-turkish](https://huggingface.co/datasets/emrecan/stsb-mt-turkish), test bölümünün her dördüncü çifti) model benzerliği ile insan puanının sıra korelasyonu (Spearman) ölçüldü. Bu depodaki küçültülmüş dosyalar kullanıldı:

| Ad | Cümle benzerliği için eğitildi mi? | Spearman |
|---|:-:|--:|
| `berturk-tumce` | Evet | **0,86** |
| `cosmos-modernbert` | Evet | 0,80 |
| `cosmos-bert` | Hayır | 0,55 |
| `berturk` | Hayır | 0,55 |

`berturk-tumce` aynı veri kümesinin eğitim bölümüyle eğitildiği için bu sınavda avantajlıdır. Cümle benzerliği için ilk iki model kullanılır, öteki ikisi karşılaştırma içindir.

- Model dosyaları 40 MB'lık parçalardadır (`ad-1.bin`, `ad-2.bin` …). Sırayla birleştirilince tek `.onnx` dosyası olur: `cat berturk-1.bin berturk-2.bin berturk-3.bin > berturk.onnx`
- `ad-sozcuk.txt` modelin sözlüğüdür: satır numarası, sözcüğün numarasıdır (0'dan başlar).
- `modeller.json` parçaları, toplam boyutu ve benzerlik eşiğini (`esik`) yazar. Eşikler küçük bir örnekle seçilmiş geçici değerlerdir, insan puanlarıyla doğrulanmamıştır.
- Tarayıcıdan okunan adres: `https://raw.githubusercontent.com/hanuce/OpenMaterials/main/modeller/modeller.json`

Modelleri yeniden üretmek için özgün dosyalar `modeller/indirilen/{ad}/` klasörüne indirilir:

```
pip install torch transformers onnx onnxruntime
python modeller/bert.py berturk
python modeller/fasttext.py modeller/indirilen/cc.tr.300.ilk120bin.vec
python modeller/genis.py modeller/indirilen/cc.tr.300.ilk120bin.vec
```

## Lisans ve kaynak

- **Defterler** (`VeriYZ/*.ipynb`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.tr), tam metni [`VeriYZ/LICENSE`](VeriYZ/LICENSE). Kaynak gösterilerek kullanılabilir, değiştirilebilir ve paylaşılabilir. Örnek: "hanuce (hanuce.com), CC BY 4.0"
- **Betikler** (`modeller/*.py`): MIT, [`modeller/LICENSE`](modeller/LICENSE)
- **Modeller ve sözcük listeleri** bu iki lisansın dışındadır, özgün sahiplerinin lisansıyla dağıtılır: [`modeller/LISANS.md`](modeller/LISANS.md)
- **Ders verisi** (`VeriYZ/veri/`) de kendi lisansını taşır:

| Dosya | Kaynak | Lisans |
|---|---|---|
| `sokak.jpg` | Fons Heijnsbroek; yüzler bulanıklaştırıldı | CC0 |
| `vikipedi.ogg` | Seslendiren: Modern primat (Wikimedia Commons) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `anons.ogg` | Kaydeden: R1410 (Wikimedia Commons) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |

- Defterlerin internetten indirdiği veri ve modellerin lisansı, ilgili defterin içinde yazar.
