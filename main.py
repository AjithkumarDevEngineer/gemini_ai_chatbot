
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional

from agents.business_agent import run_chat
from agents.genai_agent import run_agent
from config.database import Base, engine, get_db
from model.business import Business

from uuid import uuid4



@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield
    engine.dispose()


app = FastAPI(
    title="Google Gemini Business AI Agent",
    description="AI-powered business assistant",
    version="1.0.0",
    lifespan=lifespan
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
async def home():
    return {
        "message": "Google Gemini Business AI Agent is running"
    }


@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    records = db.query(Business).order_by(
        Business.id.desc()
    ).all()

    return records



class ChatRequest(BaseModel):
    user_message: str


class ChatRequest(BaseModel):
    user_message: str
    conversation_id: Optional[str] = None


@app.post("/agent")
async def agent_endpoint(request: ChatRequest):
    try:
        # Reuse existing ID or generate a new one
        conversation_id = request.conversation_id or str(uuid4())

        response = await run_chat(
            conversation_id,
            request.user_message
        )

        return {
            "status": "success",
            "conversation_id": conversation_id,
            "response": response
        }

    except Exception as e:
        print("AGENT ERROR:", repr(e))
        raise HTTPException(status_code=500, detail=str(e))