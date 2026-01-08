import os
import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# 1. AYARLAR
CSV_YOLU = "Hukuk_RAG_Birlesik_Final.csv"
DB_KLASORU = "./chroma_db_hukuk" # Klasör ismini netleştirdik

# 2. EMBEDDING MODELİ
print("🔄 Model yükleniyor (Lütfen bekleyin)...")
embedding_function = HuggingFaceEmbeddings(model_name="paraphrase-multilingual-mpnet-base-v2")

# 3. VERİTABANI KONTROLÜ VE KURULUMU
if not os.path.exists(DB_KLASORU) or len(os.listdir(DB_KLASORU)) == 0:
    print(f"⚠️ Veritabanı bulunamadı veya boş. CSV'den ({CSV_YOLU}) oluşturuluyor...")
    df = pd.read_csv(CSV_YOLU)
    # Boş verileri temizle
    df['combined_text'] = df['combined_text'].fillna("").astype(str)
    
    db = Chroma.from_texts(
        texts=df['combined_text'].tolist(),
        embedding=embedding_function,
        metadatas=df[['kanun_adi', 'madde_no']].to_dict('records'),
        persist_directory=DB_KLASORU
    )
    print("✅ Veritabanı başarıyla oluşturuldu ve kaydedildi.")
else:
    print(f"✅ Hazır veritabanı bulundu, {DB_KLASORU} üzerinden yükleniyor...")
    db = Chroma(persist_directory=DB_KLASORU, embedding_function=embedding_function)

# 4. KRİTİK TEST: GERÇEKTEN VERİ VAR MI?
count = db._collection.count()
print(f"📈 Veritabanındaki toplam madde sayısı: {count}")

if count > 0:
    print("\n--- RAG TEST SONUCU ---")
    sorgu = "İş Kanunu Madde 25/II"
    docs = db.similarity_search(sorgu, k=1)
    
    if docs:
        print(f"📌 BULDUM: {docs[0].metadata['madde_no']}")
        print(f"📄 İÇERİK: {docs[0].page_content[:200]}...")
    else:
        print("❌ Arama yapıldı ama sonuç bulunamadı.")
else:
    print("❌ HATA: Veritabanı hala boş görünüyor!")

# RAG Testini İyileştirilmiş Sorgu ile Yapalım
print("\n🔍 Nokta Atışı Sorgu Yapılıyor...")

# Sorguyu biraz daha detaylandıralım (Semantik anlamı güçlendirelim)
sorgu = "İş sözleşmesinin ahlak ve iyi niyet kurallarına aykırılık nedeniyle feshi madde 25"

# Arama (k=3 yaparak en yakın 3 sonucu görelim)
docs = db.similarity_search(sorgu, k=3)

for i, doc in enumerate(docs):
    print(f"\n--- [ADAY {i+1}] ---")
    print(f"📌 MADDE NO: {doc.metadata['madde_no']}")
    print(f"📄 İÇERİK ÖZETİ: {doc.page_content[:150]}...")