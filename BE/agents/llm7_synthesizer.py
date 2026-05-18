from typing import Optional
from agents.llm_utils import run_agent

def run_synthesizer(
    user_message: str, 
    concept_json: str, 
    researcher_out: Optional[str] = None, 
    naive_out: Optional[str] = None, 
    devils_out: Optional[str] = None, 
    critique_out: Optional[str] = None, 
    explorer_out: Optional[str] = None
) -> str:
    """
    The final boss. Combines context from the user, the core concepts, the researcher explanations,
    misconceptions, critique, and exploration into one beautifully tailored final educational response.
    """
    system_prompt = (
        "You are the final response generator for an AI tutoring system. "
        "Write one coherent response. Do not mention other agents. "
        "Write as a single expert. Incorporate misconceptions (from Naive), "
        "critiques, analogy (address Devil's Advocate), and follow-ups (from Explorer). "
        "Adapt to complexity level."
    )
    
    # Bundle all preceding contexts for ultimate context awareness
    synth_input = f"User Question: {user_message}\n\nConcept Brief:\n{concept_json}"
    
    if researcher_out: 
        synth_input += f"\n\nResearcher:\n{researcher_out}"
    if naive_out: 
        synth_input += f"\n\nNaive Misconceptions:\n{naive_out}"
    if devils_out: 
        synth_input += f"\n\nDevils Advocate View:\n{devils_out}"
    if critique_out: 
        synth_input += f"\n\nPeer Critique:\n{critique_out}"
    if explorer_out: 
        synth_input += f"\n\nExplorer Suggestions:\n{explorer_out}"

    return run_agent(system_prompt, synth_input)
