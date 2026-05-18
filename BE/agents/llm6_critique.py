from typing import Optional
from agents.llm_utils import run_agent

def run_critique(researcher_out: str, naive_out: str, devils_out: Optional[str] = None) -> str:
    """
    Acts as an educational quality reviewer.
    It takes the explanation, the naive misconceptions, and the devil's advocate's challenges,
    and returns actionable feedback on clarity and cognitive load.
    """
    system_prompt = (
        "You are an educational quality reviewer. Evaluate Clarity, Completeness, "
        "Cognitive load, Accessibility. Output 3-5 bullet points flagging content."
    )
    
    # Combine inputs to let the critic view the whole picture
    input_text = f"Researcher:\n{researcher_out}\n\nNaive:\n{naive_out}"
    if devils_out:
        input_text += f"\n\nDevils Advocate:\n{devils_out}"
        
    return run_agent(system_prompt, input_text)
