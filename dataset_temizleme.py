import json
import re

def veri_setini_kurtar(dosya_adi):
    yeni_veriler = []
    mevcut_parca = {}
    
    print(f"🛠️ {dosya_adi} tamir ediliyor...")
    
    with open(dosya_adi, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line: continue

        try:
            # Satırı JSON olarak oku
            obj = json.loads(line)
            icerik = obj.get("text", "")

            # Eğer satır zaten TAM ise (üçü de varsa) direkt ekle
            if "### Instruction" in icerik and "### Context" in icerik and "### Response" in icerik:
                yeni_veriler.append(line)
                continue

            # Eğer satır PARÇALI ise (Sadece biri varsa) birleştirme mantığına gir
            if "### Instruction" in icerik:
                mevcut_parca["instruction"] = icerik.strip()
            elif "### Context" in icerik:
                mevcut_parca["context"] = icerik.strip()
            elif "### Response" in icerik:
                mevcut_parca["response"] = icerik.strip()

            # Üç parça da tamamlandığında birleştir ve listeye ekle
            if "instruction" in mevcut_parca and "context" in mevcut_parca and "response" in mevcut_parca:
                birlesik_text = f"{mevcut_parca['instruction']} {mevcut_parca['context']} {mevcut_parca['response']}"
                # Çift boşlukları ve hatalı kaçış karakterlerini temizle
                birlesik_text = re.sub(r'\s+', ' ', birlesik_text).replace('\"', '"')
                yeni_veriler.append(json.dumps({"text": birlesik_text}, ensure_ascii=False))
                mevcut_parca = {} # Temizle

        except Exception as e:
            # JSON formatı bile bozuksa satırı düz metin olarak incele
            continue

    # Tamir edilmiş halini dosyaya geri yaz
    with open(dosya_adi, "w", encoding="utf-8") as f:
        for satir in yeni_veriler:
            f.write(satir + "\n")
    
    print(f"✅ İşlem tamam! {len(yeni_veriler)} adet tertemiz satır oluşturuldu.")

# Çalıştır
veri_setini_kurtar("hukuk_dataset_1500.jsonl")