import pandas as pd
import re
import os

# --- AYARLAR ---
DOSYALAR = [
    {"yol": "is_kanunu.txt", "ad": "4857 Sayılı İş Kanunu"},
    {"yol": "borclar_kanunu.txt", "ad": "6098 Sayılı Türk Borçlar Kanunu"}
]
CIKTI_CSV = "Hukuk_RAG_Birlesik_Final.csv"

def hukuk_metin_isleyici(dosya_listesi):
    tüm_veriler = []
    
    # Madde No, Ek Madde, Geçici Madde yakalayan Regex
    madde_regex = re.compile(r'(Madde\s+\d+|Ek\s+Madde\s+\d+|Geçici\s+Madde\s+\d+)', re.IGNORECASE)

    for dosya in dosya_listesi:
        yol = dosya["yol"]
        kanun_adi = dosya["ad"]
        
        if not os.path.exists(yol):
            print(f"⚠️ Uyarı: {yol} bulunamadı, atlanıyor...")
            continue
            
        print(f"📖 {kanun_adi} işleniyor...")
        with open(yol, 'r', encoding='utf-8') as f:
            text = f.read()

        # Ön Temizlik
        text = re.sub(r'\[\d+\]', '', text) # Dipnotlar
        text = re.sub(r'\(Ek fıkra:.*?\)', '', text) # Ek fıkra notları
        text = re.sub(r'\(Değişik:.*?\)', '', text) # Değişiklik notları
        
        parts = madde_regex.split(text)
        
        for i in range(1, len(parts), 2):
            m_no = parts[i].strip()
            m_metni = parts[i+1].strip() if i+1 < len(parts) else ""
            
            # Çoklu boşlukları temizle
            m_metni = re.sub(r'\s+', ' ', m_metni).strip()

            # --- ÖZEL BÖLME: Madde 25 (İş Kanunu) ---
            if "Madde 25" in m_no and "İş Kanunu" in kanun_adi:
                sub_sections = re.split(r'(I-|II-|III-|IV-)', m_metni)
                for j in range(1, len(sub_sections), 2):
                    label = sub_sections[j]
                    content = sub_sections[j+1].strip()
                    sub_m_no = f"{m_no} {label[:-1]}"
                    combined = f"{kanun_adi} {sub_m_no} İçerik: {content}"
                    tüm_veriler.append([kanun_adi, sub_m_no, content, combined])
            else:
                # Genel Maddeler
                if len(m_metni) > 10: # Boş maddeleri alma
                    combined = f"{kanun_adi} {m_no} İçerik: {m_metni[:2000]}"
                    tüm_veriler.append([kanun_adi, m_no, m_metni, combined])

    return pd.DataFrame(tüm_veriler, columns=['kanun_adi', 'madde_no', 'metin', 'combined_text'])

# 1. ÇALIŞTIR VE BİRLEŞTİR
df_birlesik = hukuk_metin_isleyici(DOSYALAR)

# 2. KAYDET
df_birlesik.to_csv(CIKTI_CSV, index=False, encoding='utf-8-sig')

print(f"\n✅ İşlem Tamam! Toplam {len(df_birlesik)} madde yüklendi.")
print(f"📂 Dosya oluşturuldu: {CIKTI_CSV}")

# Kontrol: Her kanundan örnek göster
print("\n🔍 Veri Seti Özeti:")
print(df_birlesik['kanun_adi'].value_counts())

