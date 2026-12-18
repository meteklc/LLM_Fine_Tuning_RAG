# ⚖️ Akıllı Hukuk Asistanı (RAG + LLM Fine-Tuning)

Türk **İş Kanunu** ve **Borçlar Kanunu** metinleri üzerine kurulmuş, halüsinasyonu azaltmak için **RAG** ile desteklenmiş ve **LoRA ile fine-tune edilmiş** bir hukuk asistanı.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/meteklc/LLM_Fine_Tuning_RAG/blob/main/hukuk_lora_final_v2.ipynb)

## 🚀 Özellikler

- **Model:** Mistral-7B-v0.3, [Unsloth](https://github.com/unslothai/unsloth) ile LoRA (r=32) fine-tuning
- **RAG:** Kanun maddeleri ChromaDB vektör veritabanında, HuggingFace embedding'leri ile aranıyor
- **Veri:** 804 kanun maddesi + Gemini ile üretilmiş ~1.400 sentetik soru-cevap senaryosu
- **Arayüz:** Gradio web arayüzü
- **Takip:** Eğitim Weights & Biases ile izlendi

## 🧭 Akış

1. **RAG hazırlığı:** Kanun metinleri maddelere bölünür, embedding'leri ChromaDB'ye yazılır.
2. **Veri seti:** Maddelerden sentetik hukuki senaryolar üretilir ve temizlenir (`hukuk_dataset_1500.jsonl`).
3. **Fine-tuning:** Mistral-7B, Unsloth + TRL `SFTTrainer` ile 150 adım eğitilir.
4. **Çıkarım:** Soru gelince ilgili maddeler RAG ile bulunur, modele bağlam olarak verilir.
5. **Arayüz:** Gradio ile soru sorup cevap alınır.

## 📁 Dosyalar

| Dosya | Açıklama |
|---|---|
| `hukuk_lora_final_v2.ipynb` | Tüm akış: RAG, veri üretimi, eğitim, test ve arayüz |
| `is_kanunu.txt`, `borclar_kanunu.txt` | Ham kanun metinleri |
| `hukuk_dataset_1500.jsonl` | Fine-tuning için üretilen soru-cevap veri seti |

## 🛠️ Kurulum

Proje Google Colab üzerinde **L4 GPU** ile geliştirildi. Yukarıdaki *Open in Colab* düğmesiyle notebook'u açıp hücreleri sırayla çalıştırabilirsiniz.

Sentetik veri üretimi adımı bir Gemini API anahtarı ister. Anahtarı koda yazmak yerine Colab'ın **Secrets** bölümüne ekleyip `google.colab.userdata.get("GEMINI_API_KEY")` ile okuyun.

## 📊 Eğitim Metrikleri

Loss değeri 150 adımda yaklaşık 1.5'ten 0.5'e düştü.

<img width="3160" height="1660" alt="W&B eğitim grafiği" src="https://github.com/user-attachments/assets/4f8011b3-80e1-4945-9f19-d8f30150ae41" />

## ⚠️ Not

Bu proje eğitim amaçlıdır ve hukuki tavsiye yerine geçmez.
