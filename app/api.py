from fastapi import FastAPI
from fastapi import Request
from fastapi.templating import Jinja2Templates

from app.schemas import (
    ChatRequest,
    ChatResponse
)

from app.chatbot import DentalChatbot

app = FastAPI()
templates = Jinja2Templates(directory="templates")

bot = DentalChatbot()


@app.get("/")
def home():

    return {
        "message": "Dental AI Assistant çalışıyor."
    }


@app.post("/chat")
def chat(
    request: ChatRequest
) -> ChatResponse:

    answer = bot.ask(
        request.message
    )

    return ChatResponse(
        answer=answer
    )

@app.get("/chat-ui")
def chat_ui(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )