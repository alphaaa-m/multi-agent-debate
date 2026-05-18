from fastapi import APIRouter, HTTPException
import json
import os
from typing import List, Dict, Any

from agents.tutor_pipeline import run_pipeline
from agents.llm1_concept_analyzer import analyze_concept
from agents.llm2_researcher import run_researcher
from agents.llm3_explorer import run_explorer
from agents.llm4_naive import run_naive
from agents.llm5_devils_advocate import run_devils_advocate
from agents.llm6_critique import run_critique
from agents.llm7_synthesizer import run_synthesizer
from models.schema import ChatRequest, ChatResponse

router = APIRouter()

STORAGE_DIR = "chat_history"
os.makedirs(STORAGE_DIR, exist_ok=True)

def load_history(session_id: str) -> List[Dict[str, Any]]:
    """Loads chat history for a given session from local JSON files."""
    file_path = os.path.join(STORAGE_DIR, f"{session_id}.json")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(session_id: str, history: List[Dict[str, Any]]):
    """Saves updated chat history back to the local storage."""
    file_path = os.path.join(STORAGE_DIR, f"{session_id}.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4)

@router.post("/chat")
async def chat_pipeline(request: ChatRequest):
    """
    Main endpoint for the orchestrated multi-agent pipeline.
    It passes the user's message through the combined workflow.
    """
    try:
        # Load recent memory, combine with active request history
        local_history = load_history(request.session_id)
        effective_history = request.history if request.history else local_history
        
        reply = run_pipeline(request.message, request.mode)
        
        # Append latest interaction and persist it
        effective_history.append({"role": "user", "content": request.message})
        effective_history.append({"role": "assistant", "content": reply})
        save_history(request.session_id, effective_history)
        
        return ChatResponse(reply=reply, history=effective_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def handle_single_bot(bot_func, request: ChatRequest, bot_name: str, *args):
    """
    A unified helper to execute individual agent functions.
    Reduces boilerplate code across individual endpoints.
    """
    try:
        session_key = f"{request.session_id}_{bot_name}"
        local_history = load_history(session_key)
        effective_history = request.history if request.history else local_history
        
        # Invoke the chosen agent's logic
        reply = bot_func(*args)
        
        effective_history.append({"role": "user", "content": request.message})
        effective_history.append({"role": "assistant", "content": reply})
        save_history(session_key, effective_history)
        
        return ChatResponse(reply=reply, history=effective_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---- Individual Agent Endpoints ---- #

@router.post("/concept-analyzer")
async def endpoint_analyzer(request: ChatRequest):
    return handle_single_bot(analyze_concept, request, "analyzer", request.message)

@router.post("/researcher")
async def endpoint_researcher(request: ChatRequest):
    return handle_single_bot(run_researcher, request, "researcher", "{}", request.message)

@router.post("/explorer")
async def endpoint_explorer(request: ChatRequest):
    return handle_single_bot(run_explorer, request, "explorer", request.message)

@router.post("/naive")
async def endpoint_naive(request: ChatRequest):
    return handle_single_bot(run_naive, request, "naive", request.message)

@router.post("/devils-advocate")
async def endpoint_devils_advocate(request: ChatRequest):
    return handle_single_bot(run_devils_advocate, request, "devils_advocate", request.message)

@router.post("/critique")
async def endpoint_critique(request: ChatRequest):
    return handle_single_bot(run_critique, request, "critique", request.message, "none")

@router.post("/synthesizer")
async def endpoint_synthesizer(request: ChatRequest):
    return handle_single_bot(run_synthesizer, request, "synthesizer", request.message, "{}", None, None, None, None, None)
