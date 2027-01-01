# Model dosyalarının kaynağı ve lisansı

Bu klasördeki `LICENSE` (MIT) yalnız `.py` betikleri içindir. Model ve sözcük dosyalarının lisansı aşağıdadır.

| Dosya | Kaynak | Lisans | Yapılan değişiklik |
|---|---|---|---|
| `berturk-*` | [dbmdz/bert-base-turkish-cased](https://huggingface.co/dbmdz/bert-base-turkish-cased) | MIT (`lisans/berturk-MIT.txt`) | ONNX int8'e çevrildi, 40 MB'lık parçalara bölündü |
| `berturk-tumce-*` | [emrecan/bert-base-turkish-cased-mean-nli-stsb-tr](https://huggingface.co/emrecan/bert-base-turkish-cased-mean-nli-stsb-tr) | Apache 2.0 (`lisans/Apache-2.0.txt`) | ONNX int8'e çevrildi, parçalara bölündü |
| `cosmos-bert-*` | [ytu-ce-cosmos/turkish-base-bert-uncased](https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased) | MIT (`lisans/cosmos-bert-MIT.txt`) | ONNX int8'e çevrildi, parçalara bölündü |
| `cosmos-modernbert-*` | [ytu-ce-cosmos/modernbert-tr-embed](https://huggingface.co/ytu-ce-cosmos/modernbert-tr-embed) | Apache 2.0 (`lisans/Apache-2.0.txt`) | Yayımlanan int8 ONNX dosyası parçalara bölündü |
| `fasttext-sozcuk.txt`, `genis-sozcuk.txt` | [fastText cc.tr.300](https://fasttext.cc/docs/en/crawl-vectors.html) (Grave ve diğ., 2018) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | Yalnız sözcük listesi alındı, süzüldü; aynı lisansla dağıtılır |
