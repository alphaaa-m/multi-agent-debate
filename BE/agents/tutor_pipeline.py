import json
from agents.llm1_concept_analyzer import analyze_concept
from agents.llm2_researcher import run_researcher
from agents.llm3_explorer import run_explorer
from agents.llm4_naive import run_naive
from agents.llm5_devils_advocate import run_devils_advocate
from agents.llm6_critique import run_critique
from agents.llm7_synthesizer import run_synthesizer

def run_pipeline(user_message: str, mode: str) -> str:
    """
    Coordinates data flow between multiple specialized agents based on user mode.
    Each mode triggers a different combination of agents to progressively structure a deeper understanding.
    """
    
    # 1. Concept Analyzer (Always runs)
    # Extracts the core subject and context from the user's initial query.
    analyzer_out = analyze_concept(user_message)

    # Initialize intermediate memory logic
    researcher_out = None
    explorer_out = None
    naive_out = None
    devils_out = None
    critique_out = None

    # Step 2: Main research phase
    if mode in ["Quick Learn", "Deep Dive", "Beginner Mode", "Debate Mode", "Exam Mode"]:
        researcher_out = run_researcher(analyzer_out, user_message)
    
    # Step 3: Introduce alternative perspectives and beginner misconceptions
    if mode in ["Beginner Mode", "Deep Dive", "Debate Mode"]:
        naive_out = run_naive(researcher_out)
        critique_out = run_critique(researcher_out, naive_out)

    # Step 4: Add complexity with a devil's advocate and critique it
    if mode in ["Debate Mode", "Deep Dive"]:
        devils_out = run_devils_advocate(researcher_out)
        # Re-run critique to account for the devil's advocate arguments
        critique_out = run_critique(researcher_out, naive_out, devils_out)

    # Step 5: Advanced exploration
    if mode in ["Deep Dive", "Exam Mode"]:
        explorer_out = run_explorer(researcher_out)

    # Step 6: Synthesis (Always runs)
    # The final synthesizer summarizes all independent steps into coherent user feedback.
    synth_out = run_synthesizer(
        user_message=user_message,
        concept_json=analyzer_out,
        researcher_out=researcher_out,
        naive_out=naive_out,
        devils_out=devils_out,
        critique_out=critique_out,
        explorer_out=explorer_out
    )
    
    # Bundle debugging or explanatory output together to make the pipeline process clear
    final_reply = "## ⚙️ Tutor Pipeline Execution Details\n\n"
    final_reply += f"### 1. Concept Analyzer\n{analyzer_out}\n\n"
    
    if researcher_out:
        final_reply += f"### 2. Researcher\n{researcher_out}\n\n"
    if explorer_out:
        final_reply += f"### 3. Explorer\n{explorer_out}\n\n"
    if naive_out:
        final_reply += f"### 4. Naive (Beginner Misconceptions)\n{naive_out}\n\n"
    if devils_out:
        final_reply += f"### 5. Devil's Advocate\n{devils_out}\n\n"
    if critique_out:
        final_reply += f"### 6. Critique\n{critique_out}\n\n"
        
    final_reply += f"### 7. Synthesizer (Final Response)\n{synth_out}"
    
    return final_reply
