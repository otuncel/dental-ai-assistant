import json
from urllib import response

from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(
    api_key=GEMINI_API_KEY
)
def detect_intent(message, conversation_history=""):

    prompt = f"""
Aşağıdaki konuşmayı analiz et.

Konuşma:

{conversation_history}

En son kullanıcı mesajının niyetini belirle.

JSON formatında cevap ver:

{{
    "intent": "",
    "service": ""
}}

Intent seçenekleri:

- price_question
- address_question
- phone_question
- working_hours_question
- service_question
- general_question

Bilinen hizmetler:

- İmplant Tedavisi
- Kanal Tedavisi
- Diş Beyazlatma

Kurallar:

- Service alanına yalnızca bilinen hizmetlerden birini yaz.
- Hizmet bulunamazsa service alanını boş bırak.
- Sadece JSON döndür.
- Açıklama ekleme.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("\nRAW RESPONSE:")
    print(response.text)

    raw_text = response.text.strip()

    print("\nRAW RESPONSE:")
    print(raw_text)

    try:
        return json.loads(raw_text)

    except Exception:

        return {
        "intent": "general_question",
        "service": ""
        }