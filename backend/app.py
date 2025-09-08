from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Simatic Chatbot (Test Mode)")

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # للـ frontend المحلي فقط
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# simple in-memory conversation store
CONVERSATIONS = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str = None

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    # session id
    session = req.session_id or "test_session"
    history = CONVERSATIONS.get(session, [])

    # reply simulated
    assistant_msg = f"بوت تجريبي: لقد قلت '{req.message}'"

    # حفظ المحادثة
    history.append({"role": "user", "content": req.message})
    history.append({"role": "assistant", "content": assistant_msg})
    CONVERSATIONS[session] = history

    return {"reply": assistant_msg}