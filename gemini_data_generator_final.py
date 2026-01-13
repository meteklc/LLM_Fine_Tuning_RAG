import google.generativeai as genai
import json
import time

# 1. Ayarlar
MODEL_NAME = 'models/gemini-2.5-flash' # Listenizdeki en hızlı model
API_KEY = "AIzaSyAPh8JKvM5EucB8E1LtLXKao5MbggdHTUo"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

OUTPUT_FILE = "hukuk_dataset_1500.jsonl"
HEDEF_VERI_SAYISI = 1500

KONULAR = [
    "İhbar Tazminatı ve Bildirim Süreleri", "Kıdem Tazminatı ve Tavan Hesabı",
    "Gece Çalışması ve Fazla Mesai", "Rekabet Yasağı Kaydı (TBK 444)",
    "Haksız Fesih ve Kötüniyet Tazminatı", "İş Kazası Kusur Oranları ve Tazminat",
    "Mobbing ve Manevi Tazminat İspatı", "Yıllık İzin Ücreti ve Zamanaşımı",
    "Sendikal Tazminat ve Şartları", "Analık ve Süt İzni Hakları",
    "Engelli İşçi Çalıştırma Yükümlülüğü", "İşyeri Devri ve İşçi Hakları"
]

def mevcut_satir_sayisi(dosya):
    try:
        with open(dosya, "r", encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        return 0

# 2. Üretim Döngüsü
mevcut = mevcut_satir_sayisi(OUTPUT_FILE)
konu_index = 0

print(f"🔄 {mevcut} veriden devam ediliyor. Hedef: {HEDEF_VERI_SAYISI}")

while mevcut < HEDEF_VERI_SAYISI:
    konu = KONULAR[konu_index % len(KONULAR)]
    print(f"📈 Mevcut: {mevcut}/{HEDEF_VERI_SAYISI} | İşleniyor: {konu}")

    prompt = f"""
    Sen kıdemli Türk İş Hukuku avukatısın. "{konu}" hakkında 10 adet FARKLI vaka üret.
    KURAL: Cevapta 4857 SK'nın TBK'ya göre önceliğini vurgula.
    FORMAT: {{"text": "### Instruction: [Soru]\\n### Context: [Madde]\\n### Response: [ÖNCELİK: NORMAL] [Cevap]"}}
    Her satırda tam olarak bir JSON objesi olsun.
    """

    try:
        response = model.generate_content(prompt)
        # response.text bazen boş gelebilir veya markdown blokları içerebilir
        raw_text = response.text.replace('```json', '').replace('```', '').strip()
        lines = raw_text.split('\n')
        
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            for line in lines:
                if '{"text":' in line.strip():
                    f.write(line.strip() + "\n")
                    mevcut += 1
        
        konu_index += 1
        time.sleep(5) # Hız sınırına takılmamak için
        
    except Exception as e:
        print(f"⚠️ Geçici Hata Oluştu: {e}. 10 saniye sonra tekrar denenecek...")
        time.sleep(10)
        continue # Hatada durma, bir sonraki döngüye geç

print(f"✅ Başardık! {OUTPUT_FILE} hazır.")