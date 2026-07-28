from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.chatbot_service import ChatbotService
from backend.schemas import ChatRequest, ChatResponse

app = FastAPI(
    title="Mental Health Chatbot API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Later change to React URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chatbot = ChatbotService()


@app.get("/")
def root():
    return {
        "message": "Mental Health Chatbot API Running"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    result = chatbot.chat(

        user_id=request.user_id,

        question=request.message

    )

    return ChatResponse(

        response=result["response"],

        sources=result["sources"],

        intent=result["intent"],

        profile=result["profile"]

    )