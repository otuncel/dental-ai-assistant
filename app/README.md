# 🦷 Dental AI Assistant

Yapay zeka destekli diş kliniği müşteri asistanı.

Bu proje, diş kliniklerinin müşterilerine 7/24 bilgi verebilmesi amacıyla geliştirilmiş AI destekli bir chatbot çözümüdür. Sistem, klinik bilgilerini JSON tabanlı bir bilgi kaynağından okumakta, kullanıcı niyetini analiz etmekte ve uygun durumlarda Gemini API ile doğal dil yanıtları üretmektedir.

---

## 🚀 Özellikler

- Intent Detection (Niyet Tespiti)
- Service Detection (Hizmet Tespiti)
- Conversation State (Bağlam Takibi)
- FAQ Katmanı
- JSON Tabanlı Bilgi Yönetimi
- Gemini API Entegrasyonu
- FastAPI Backend
- Web Tabanlı Chat Arayüzü
- Hallucination (Uydurma Bilgi) Kontrolü
- Takip Sorularını Anlayabilme

---

## 🏗️ Sistem Mimarisi

```text
Kullanıcı
    │
    ▼
Web Chat Arayüzü
    │
    ▼
FastAPI Backend
    │
    ▼
Intent Detection
    │
    ▼
Business Rules
    │
    ├── JSON Knowledge Base
    │
    └── Gemini API
    │
    ▼
Cevap
```

---

## 💬 Örnek Kullanım

### Fiyat Sorgusu

**Kullanıcı**

```text
İmplant ne kadar?
```

**Bot**

```text
İmplant Tedavisi 15000 TL'den başlamaktadır.
```

---

### Bağlam Takibi

**Kullanıcı**

```text
İmplant ne kadar?
```

**Bot**

```text
İmplant Tedavisi 15000 TL'den başlamaktadır.
```

**Kullanıcı**

```text
Peki diş beyazlatma?
```

**Bot**

```text
Diş Beyazlatma 4000 TL'den başlamaktadır.
```

---

### Bilinmeyen Hizmet

**Kullanıcı**

```text
Peki ya lamina kaplama?
```

**Bot**

```text
Bu hizmet kliniğimizde sunulan hizmetler arasında bulunmamaktadır.
Detaylı bilgi için bizimle iletişime geçebilirsiniz.
```

---

## 🛠️ Kullanılan Teknolojiler

- Python
- FastAPI
- Gemini API
- Pydantic
- Jinja2
- HTML
- CSS
- JavaScript

---

## 📂 Proje Yapısı

```text
dental-ai-assistant/
│
├── app/
│   ├── api.py
│   ├── chatbot.py
│   ├── clinic_loader.py
│   ├── config.py
│   ├── faq.py
│   ├── intent_detector.py
│   ├── prompts.py
│   ├── response_builder.py
│   └── schemas.py
│
├── data/
│   └── clinic.json
│
├── templates/
│   └── index.html
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Kurulum

### 1. Ortam oluştur

```bash
conda create -n dental-ai python=3.11 -y
conda activate dental-ai
```

### 2. Bağımlılıkları kur

```bash
pip install -r requirements.txt
```

### 3. API anahtarını ekle

`.env` dosyası oluştur:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 4. Uygulamayı çalıştır

```bash
uvicorn app.api:app --reload
```

---

## 🌐 Erişim

Swagger Dokümantasyonu:

```text
http://127.0.0.1:8000/docs
```

Chat Arayüzü:

```text
http://127.0.0.1:8000/chat-ui
```

---

## 🎯 Proje Kazanımları

Bu proje kapsamında:

- Yapay zeka destekli chatbot geliştirme
- FastAPI backend geliştirme
- Gemini API kullanımı
- Intent Detection mimarisi
- Conversation State yönetimi
- Business Rule tasarımı
- Knowledge Base yaklaşımı

uygulanmıştır.