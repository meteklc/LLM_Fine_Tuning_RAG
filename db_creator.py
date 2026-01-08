import os
# --- BİRİNCİ ADIM: WINDOWS SQLITE YAMASI ---
# Bu kısım Windows'ta ChromaDB'nin donmasını/hata vermesini engeller
try:
    __import__('pysqlite3')
    import sys
    sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
except ImportError:
    print("Not: pysqlite3-binary bulunamadı, varsayılan sqlite kullanılacak.")

import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# 1. AYARLAR
CSV_YOLU = "Hukuk_RAG_Birlesik_Final.csv"
DB_DIZINI = "./chroma_db_hukuk"  # Verilerin saklanacağı yer

# 2. VERİYİ YÜKLE
df = pd.read_csv(CSV_YOLU)
df['combined_text'] = df['combined_text'].fillna("").astype(str)

# 3. EMBEDDING MODELİ
print("🔄 Embedding modeli yükleniyor...")
embedding_function = HuggingFaceEmbeddings(model_name="paraphrase-multilingual-mpnet-base-v2")

# 4. CHROMADB OLUŞTUR VE DİSKE MÜHÜRLE
print(f"💾 {len(df)} madde '{DB_DIZINI}' klasörüne kaydediliyor...")

# Bu komut klasörü yoksa oluşturur, varsa içine yazar
vectordb = Chroma.from_texts(
    texts=df['combined_text'].tolist(),
    embedding=embedding_function,
    metadatas=df[['kanun_adi', 'madde_no']].to_dict('records'),
    persist_directory=DB_DIZINI
)

print("✅ Veritabanı başarıyla diske kaydedildi!")

# 5. KONTROL TESTİ (Klasörden okuma testi)
print("🔄 Klasörden geri yükleme test ediliyor...")
db_test = Chroma(persist_directory=DB_DIZINI, embedding_function=embedding_function)
count = db_test._collection.count()
print(f"📈 Veritabanındaki toplam madde sayısı: {count}")