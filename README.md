# 🦷 Dental AI Assistant

AI destekli diş kliniği müşteri asistanı.

Bu proje, diş kliniklerinin müşterilerine 7/24 otomatik bilgi verebilmesi için geliştirilmiştir. Sistem kullanıcı niyetini analiz eder, klinik verilerini JSON tabanlı bilgi kaynağından okur ve gerektiğinde Gemini API kullanarak doğal dil cevapları üretir.

---

## 🚀 Öne Çıkan Özellikler

✅ Intent Detection (Niyet Analizi)

✅ Service Detection (Hizmet Tespiti)

✅ Conversation State Management

✅ FAQ Katmanı

✅ JSON Knowledge Base

✅ Hallucination Prevention

✅ Gemini API Entegrasyonu

✅ FastAPI Backend

✅ Responsive Web Chat Interface

✅ Context-Aware Follow-Up Questions

---

## 🏗️ Sistem Mimarisi

```text
User
 │
 ▼
Web Chat Interface
 │
 ▼
FastAPI Backend
 │
 ▼
Intent Detection
 │
 ▼
Business Rules Layer
 │
 ├─ FAQ Layer
 │
 ├─ JSON Knowledge Base
 │
 └─ Gemini API
 │
 ▼
Response
```

---

## 💬 Örnek Senaryolar

### Fiyat Sorgulama

**Kullanıcı**

```text
İmplant ne kadar?
```

**Asistan**

```text
İmplant Tedavisi 15000 TL'den başlamaktadır.
```

---

### Konuşma Bağlamını Takip Etme

**Kullanıcı**

```text
İmplant ne kadar?
```

**Asistan**

```text
İmplant Tedavisi 15000 TL'den başlamaktadır.
```

**Kullanıcı**

```text
Peki diş beyazlatma?
```

**Asistan**

```text
Diş Beyazlatma 4000 TL'den başlamaktadır.
```

**Kullanıcı**

```text
Ya kanal tedavisi?
```

**Asistan**

```text
Kanal Tedavisi 5000 TL'den başlamaktadır.
```

---

### Bilinmeyen Hizmet Tespiti

**Kullanıcı**

```text
Peki ya lamina kaplama?
```

**Asistan**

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
└── main.py
```

---

## ⚙️ Kurulum

### 1) Conda ortamı oluştur

```bash
conda create -n dental-ai python=3.11 -y
```

### 2) Ortamı aktifleştir

```bash
conda activate dental-ai
```

### 3) Bağımlılıkları kur

```bash
pip install -r requirements.txt
```

### 4) API anahtarını ekle

`.env` dosyası oluştur:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 5) Uygulamayı başlat

```bash
uvicorn app.api:app --reload
```

---

## 🌐 Erişim

### Swagger API Dokümantasyonu

```text
http://127.0.0.1:8000/docs
```

### Chat Arayüzü

```text
http://127.0.0.1:8000/chat-ui
```
