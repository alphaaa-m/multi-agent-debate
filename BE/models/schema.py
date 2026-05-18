from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class ChatRequest(BaseModel):
    """
    Defines the structure of the data we expect from the frontend or user.
    """
    message: str
    session_id: Optional[str] = "default"  # Tracks unique user conversations
    from_bot: Optional[str] = None         # Identifies if a bot is talking to another bot
    history: List[Dict[str, Any]] = []    # Current conversation history
    mode: Optional[str] = "Deep Dive"      # The interaction mode for the pipeline (e.g., 'Deep Dive', 'Debate')

class ChatResponse(BaseModel):
    """
    Defines the standard structure of the response we send back.
    """
    reply: str
    history: List[Dict[str, Any]]