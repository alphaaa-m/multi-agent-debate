from agents.llm_utils import run_agent

def run_devils_advocate(researcher_out: str) -> str:
    """
    Acts as a critical peer reviewer.
    Challenges the researcher's assumptions, pushing the argument to edge cases.
    """
    system_prompt = (
        "You are a critical peer reviewer. Given an explanation, identify 1-2 places "
        "where analogy breaks down, edge cases ignored, or oversimplified. "
        "Do not invent false claims. Format: plain numbered list. Provide a confidence score float."
    )
    
    return run_agent(system_prompt, researcher_out)
