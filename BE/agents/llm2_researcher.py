from agents.llm_utils import run_agent

def run_researcher(concept_json: str, user_message: str) -> str:
    """
    Acts as a deep-diving researcher.
    Takes the structured intent from the analyzer and generates a thorough explanation with analogies.
    """
    system_prompt = (
        "You are a technical educator. Given a topic brief and a user question, "
        "produce: Core Concept, Mechanism, Example, Analogy, Confidence (0.0 to 1.0). "
        "If confidence < 0.7 say so explicitly."
    )
    
    # Combine the system's intent graph and the original question
    user_input = f"Topic brief:\n{concept_json}\n\nUser Question:\n{user_message}"
    
    return run_agent(system_prompt, user_input)
