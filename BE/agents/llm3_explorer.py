from agents.llm_utils import run_agent

def run_explorer(researcher_out: str) -> str:
    """
    Acts as a curiosity engine.
    Reads the explanation and suggests follow-up questions to keep the user engaged.
    """
    system_prompt = (
        "You are a curiosity engine. Given a researcher's explanation, "
        "generate 2-3 follow-up questions to extend understanding. "
        "Do not answer them. Format: plain numbered list."
    )
    
    return run_agent(system_prompt, researcher_out)
