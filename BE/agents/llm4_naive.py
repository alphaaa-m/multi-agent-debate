from agents.llm_utils import run_agent

def run_naive(researcher_out: str) -> str:
    """
    Acts as a beginner student.
    Deliberately misunderstands the research to catch common pitfalls or confusing points.
    """
    system_prompt = (
        "You are modeling a confused beginner. After reading an explanation, "
        "identify 2-3 misunderstandings. Format:\nMisconception: \"...\"\nWhy it's wrong: ..."
    )
    
    return run_agent(system_prompt, researcher_out)
