from google import genai

from app.config import GEMINI_API_KEY
from app.prompts import SYSTEM_PROMPT

from app.clinic_loader import load_clinic_data
from app.faq import find_faq_answer

from app.intent_detector import detect_intent
from app.response_builder import *


class DentalChatbot:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.history = []
        self.max_history = 20
        self.clinic_data = load_clinic_data()
        self.last_intent = None
        self.last_service = None

    def ask(self, user_message):
        self.history.append(
        f"Kullanıcı: {user_message}"
        )
        self.history = self.history[-self.max_history:]
        faq_answer = find_faq_answer(user_message, self.clinic_data["faq"])
        if faq_answer:
            return faq_answer
        conversation_history = "\n".join(self.history[-6:])
        intent = detect_intent(user_message, conversation_history)
        # short_message = user_message.strip().lower()

        if (
            self.last_intent == "price_question"
            and intent["intent"] == "service_question"
            and intent["service"]
        ):
            intent["intent"] = "price_question"
        # FOLLOW_UP_WORDS = ["peki","ya","tamam","diş beyazlatma","kanal tedavisi","implant"]
        if (
            self.last_intent == "price_question"
    and len(user_message.split()) <= 4
        ):
            if intent["service"]:
                intent["intent"] = "price_question"
        if intent.get("intent"):
            self.last_intent = intent["intent"]

        if intent.get("service"):
            self.last_service = intent["service"]

        if intent["intent"] == "price_question":

            if not intent["service"]:

                return build_unknown_service_response()

            return build_price_response(self.clinic_data, intent["service"])
        if intent["intent"] == "phone_question":

            return build_phone_response(self.clinic_data)

        if intent["intent"] == "address_question":

            return build_address_response(self.clinic_data)

        if intent["intent"] == "working_hours_question":

            return build_working_hours_response(self.clinic_data)
        
        

        self.history.append(
            f"Kullanıcı: {user_message}"
        )

        self.history = self.history[-self.max_history:]
        clinic_info = str(self.clinic_data)

        conversation = "\n".join(self.history)

        prompt = f"""
        {SYSTEM_PROMPT}

        Klinik Verileri:

        {clinic_info}

        Sohbet Geçmişi:

        {conversation}

        Asistan:
        """

        try:
            response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

            answer = response.text
        except Exception:
            answer = (
        "Şu anda hizmet veremiyoruz. "
        "Lütfen daha sonra tekrar deneyiniz."
    )

        self.history.append(
        f"Asistan: {answer}"
        )

        self.history = self.history[-self.max_history:]

        return answer