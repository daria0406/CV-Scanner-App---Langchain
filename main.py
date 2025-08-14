from dotenv import load_dotenv
from typing import TypedDict
from langgraph.graph import StateGraph, END
from typing import Dict, List 
from agents import analyze_job_description, screen_resumes, evaluate_candidates, rank_candidates
from tools import read_job_description, read_resumes
import os
from langchain_anthropic import ChatAnthropic
import sys

# Load environment variables from .env file
load_dotenv()

# Check if the API key is available after attempting to load it.
if not os.getenv("ANTHROPIC_API_KEY"):
    print("ERROR: langchain_anthropicAPI Key not found.")
    print("Please create a .env file in the same directory as this script and add your ANTHROPIC_API_KEY to it.")
    sys.exit(1)

# Initialize the Language Model. LangChain will automatically find the API key
# from the environment variables loaded by `load_dotenv()`.
llm = ChatAnthropic(model="claude-3-5-sonnet-20240620", temperature=0.2)

# --- 1. Define the State for our Graph ---
class GraphState(TypedDict):
    job_description: str
    job_analysis: str
    resumes: List[Dict[str, str]]
    screened_candidates: List[Dict[str, str]]
    evaluated_candidates: List[Dict[str, str]]
    final_ranking: str

# --- 2. Define the Graph and its Nodes ---
workflow = StateGraph(GraphState)

workflow.add_node("job_analyst", lambda state: analyze_job_description(state, llm=llm))
workflow.add_node("cv_screener", lambda state: screen_resumes(state, llm=llm))
workflow.add_node("candidate_evaluator", lambda state: evaluate_candidates(state, llm=llm))
workflow.add_node("hiring_manager", lambda state: rank_candidates(state, llm=llm))

# --- 3. Define the Edges of the Graph ---
workflow.set_entry_point("job_analyst")
workflow.add_edge("job_analyst", "cv_screener")
workflow.add_edge("cv_screener", "candidate_evaluator")
workflow.add_edge("candidate_evaluator", "hiring_manager")
workflow.add_edge("hiring_manager", END)

# --- 4. Compile the Graph ---
app = workflow.compile()

# --- 5. Run the Recruitment Workflow ---
def run_recruitment_pipeline():
    """
    Executes the entire recruitment process.
    """
    print("--- Starting Recruitment Pipeline ---")
    job_desc = read_job_description()
    resume_data = read_resumes()

    if "Error" in job_desc:
        print(f"Failed to start pipeline: {job_desc}")
        return
    if not resume_data:
        print("Failed to start pipeline: No resumes found in the 'cvs' directory.")
        return

    initial_state = {
        "job_description": job_desc,
        "resumes": resume_data,
    }

    print(f"\nFound {len(resume_data)} resumes to process.")
    print("Invoking the agentic workflow...\n")

    final_state = app.invoke(initial_state)

    print("\n\n--- Recruitment Pipeline Finished ---")
    print("\n--- Final Candidate Ranking ---")
    print(final_state.get("final_ranking", "No ranking was generated."))
    print("\n---------------------------------")


if __name__ == "__main__":
    run_recruitment_pipeline()