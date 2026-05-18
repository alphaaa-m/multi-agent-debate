import json
from agents.llm_utils import run_agent

def analyze_concept(user_message: str) -> str:
    """
    Acts as the initial brain of the system.
    Determines what the user is asking and figures out the best way to handle it.
    """
    system_prompt = (
        "You are a learning intent analyzer. Given a user's question, output a JSON object with: "
        '"topic", "complexity", "goal", "mode" (explain/compare/debug/explore). Output ONLY valid JSON.'
    )
    
    # Call the LLM with the prompt
    out = run_agent(system_prompt, user_message)
    
    # Ensure the output is valid JSON; provide a sensible fallback if it fails
    try:
        json.loads(out)
        return out
    except ValueError:
        fallback = {
            "topic": "unknown", 
            "complexity": "intermediate", 
            "goal": "explain", 
            "mode": "explain"
        }
        return json.dumps(fallback)
