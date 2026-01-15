# ⚖️ Akıllı Hukuk Asistanı (RAG & LLM)

Bu proje, Türk İş Hukuku ve Borçlar Kanunu metinlerini temel alarak eğitilmiş, halüsinasyonu minimize edilmiş bir hukuk asistanıdır.

## 🚀 Özellikler
- **Model:** Mistral-7B-v0.3 (Unsloth ile Fine-tune edildi)
- **RAG:** ChromaDB tabanlı Vektör Veritabanı
- **Arayüz:** Gradio Web UI
- **Veri:** 804 Kanun maddesi + 1400 Sentetik senaryo

## 🛠️ Kurulum
Proje Google Colab üzerinde L4 GPU kullanılarak geliştirilmiştir. 
`hukuk_lora_final.ipynb` dosyasını Colab'da açarak çalıştırabilirsiniz.

## 📊 Eğitim Metrikleri
Eğitim WandB üzerinden takip edilmiştir. Loss değeri 150 adımda 1.5'ten 0.5 seviyesine indirilmiştir.
