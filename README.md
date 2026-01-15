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
<img width="3160" height="1660" alt="W B Chart 15 01 2026 19_55_58" src="https://github.com/user-attachments/assets/4f8011b3-80e1-4945-9f19-d8f30150ae41" />
