import re
import pandas as pd
import os

# ----------------------------------------------------------------------
# YAPILANDIRMA (Lütfen Dosya Adınızı Buraya Girin)
# ----------------------------------------------------------------------
TXT_DOSYA_YOLU = "1.5.6098.txt" 
KANUN_ADI = "6098 Sayılı Türk Borçlar Kanunu"
CIKTI_DOSYASI = "6098_Borclar_Kanunu_Chunks.csv" 
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# 1. TXT DOSYASINDAN METİN ÇIKARMA FONKSİYONU
# ----------------------------------------------------------------------
def read_text_file(file_path):
    """Belirtilen yoldaki TXT dosyasından metin çıkarır."""
    print(f"-> {file_path} dosyası okunuyor...")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            raw_text = f.read()
        print("-> Metin başarıyla okundu.")
        return raw_text
    except FileNotFoundError:
        print(f"HATA: Dosya bulunamadı: {file_path}")
        return None
    except Exception as e:
        print(f"HATA: Dosya okuma sırasında bir hata oluştu: {e}")
        return None

# ----------------------------------------------------------------------
# 2. ESAS TEMİZLİK FONKSİYONU (YENİ VE KRİTİK)
# ----------------------------------------------------------------------
def clean_madde_metni(metin):
    """
    Madde metninden dipnot referanslarını, bölüm/kısım başlıklarını ve
    madde sonlarındaki gereksiz metinleri temizler.
    """
    
    # 1. Parantez içindeki dipnot referanslarını temizle (Örn: [1], [2] vb.)
    metin = re.sub(r'\[\d+\]', '', metin)
    
    # 2. 'Mülga' veya 'Ek fıkra' gibi düzenleme etiketlerini temizle
    metin = re.sub(r'\((Ek\s+fıkra|Değişik|Mülga|İptal).*?\)', '', metin)

    # 3. Yürürlükten kaldırılan metin parçalarını temizle (Örn: (...))
    metin = re.sub(r'\(\.\.\.\)', '', metin)

    # 4. Madde sonundaki muhtemel gereksiz başlıkları ve alt başlıkları temizle.
    # Bu, Borçlar Kanunu'nda gördüğünüz "2. İkinci derecedeki noktalar" gibi ifadeleri hedefler.
    # Genellikle bu başlıklar tek bir cümlenin sonundadır.
    
    # Son nokta veya noktalı virgülden sonra gelen büyük harfli başlıkları/etiketleri temizle
    # Bu regex, cümlenin bittiği yerden sonraki alt başlıkları hedef alır.
    metin = re.sub(r'[\.;]\s+([A-ZÇŞĞİÖÜ][^a-zçşğiöü]*)$', '.', metin)
    
    # Çoklu boşlukları tek boşluğa indir
    metin = re.sub(r'\s+', ' ', metin).strip()
    
    return metin

# ----------------------------------------------------------------------
# 3. NİHAİ PARÇALAMA FONKSİYONU (Temizlik Entegre Edildi)
# ----------------------------------------------------------------------

def chunk_law_text_ultimate_clean(raw_text, kanun_adi):
    """
    Metni parçalar ve temizlik fonksiyonunu her parçaya uygular.
    """
    if not raw_text: return []

    print("-> Metin, nihai esnek kalıba göre parçalanıyor ve temizleniyor...")
    
    # Adım A: Agresif Ön Temizlik (Dipnotlar, parantezler, Unicode karakterler)
    text = raw_text.replace('\n', ' ').replace('\r', ' ').replace(' ', ' ')
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Adım B: Düzenli İfade (Regex)
    madde_regex = re.compile(
        r'(Madde\s+\d+|Ek\s+Madde\s+\d+|Geçici\s+Madde\s+\d+)', re.IGNORECASE
    )
    
    parts = madde_regex.split(text)
    chunks = []
    
    for i in range(1, len(parts), 2):
        madde_no = parts[i].strip() 
        madde_metni = parts[i+1].strip() if i+1 < len(parts) else ""

        if madde_metni:
            madde_metni = re.sub(r'^[-\–\.:]+\s*', '', madde_metni).strip()
            
            # KRİTİK: Temizleme fonksiyonunu burada çağırıyoruz
            madde_metni_temiz = clean_madde_metni(madde_metni)
            
            if madde_metni_temiz and len(madde_metni_temiz.split()) > 10:
                full_metin = f"{madde_no}. {madde_metni_temiz}"
                
                chunks.append({
                    "kanun_adi": kanun_adi,
                    "madde_no": madde_no,
                    "metin": full_metin,
                    "chunk_id": f"{kanun_adi.replace(' ', '_')}_{madde_no.replace(' ', '_')}"
                })

    return chunks

# ----------------------------------------------------------------------
# 4. ANA ÇALIŞTIRMA BLOĞU
# ----------------------------------------------------------------------
if __name__ == "__main__":
    
    if not os.path.exists(TXT_DOSYA_YOLU):
        print(f"\nHATA: Lütfen '{TXT_DOSYA_YOLU}' dosyasını bu klasöre yerleştirin.")
    else:
        raw_text = read_text_file(TXT_DOSYA_YOLU)
        
        if raw_text:
            madde_chunks = chunk_law_text_ultimate_clean(raw_text, KANUN_ADI) 
            
            if madde_chunks:
                df = pd.DataFrame(madde_chunks)
                df.to_csv(CIKTI_DOSYASI, index=False)
                
                print("\n" + "="*70)
                print(f"✅ {KANUN_ADI} Veri Hazırlığı ve Temizliği Tamamlandı!")
                print(f"Toplam {len(df)} adet temizlenmiş madde parçası (chunk) oluşturuldu.")
                print(f"Veriler: {CIKTI_DOSYASI} dosyasına kaydedildi.")
                print("="*70)
                
                print("\nÖrnek Çıktı (İlk 3 Madde, Temizlenmiş):")
                print(df[['madde_no', 'metin']].head(3).to_markdown(index=False))
            else:
                print("HATA: Metin parçalanamadı veya çok az madde bulundu.")