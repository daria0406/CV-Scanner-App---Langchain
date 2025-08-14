from langchain_anthropic import ChatAnthropic
from langchain.prompts import ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage
from typing import Dict, List 


# --- Agent 1: Job Analyst ---
def analyze_job_description(state: Dict, llm: ChatAnthropic) -> Dict:
    """
    Analyzes the job description to extract key criteria.
    """
    print("--- Running Job Analyst Agent ---")
    job_description = state.get('job_description', '')
    if not job_description or "Error" in job_description:
        return {"job_analysis": "Error: Job description is missing or could not be read."}

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="You are a professional HR analyst. Your task is to analyze the provided job description and extract the key criteria for evaluating candidates. Focus on skills, experience, and qualifications. Present this as a clear, structured list."),
        HumanMessage(content=f"Here is the job description:\n\n{job_description}")
    ])

    chain = prompt | llm
    response = chain.invoke({})
    
    analysis = response.content
    print(f"Job Analysis Complete:\n{analysis}\n")
    return {"job_analysis": analysis}

# --- Agent 2: CV Screener ---
def screen_resumes(state: Dict, llm: ChatAnthropic) -> Dict:
    """
    Screens resumes against the job analysis criteria.
    """
    print("--- Running CV Screener Agent ---")
    job_analysis = state.get('job_analysis', '')
    resumes = state.get('resumes', [])
    
    if not resumes:
        return {"screened_candidates": []}

    screened_candidates = []
    for resume in resumes:
        print(f"Screening resume: {resume['filename']}")
        
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content="You are an expert resume screener. Compare the following resume against the provided job criteria. Determine if the candidate is a potential match. Provide a brief 'match_summary' and a boolean 'is_match' field."),
            HumanMessage(content=f"**Job Criteria:**\n{job_analysis}\n\n**Candidate's Resume:**\n{resume['content']}")
        ])
        
        chain = prompt | llm
        response = chain.invoke({})
        
        result_text = response.content.lower()
        is_match = "is_match: true" in result_text or "true" in result_text.split("\n")[-1]

        if is_match:
            screened_candidates.append({
                "filename": resume['filename'],
                "content": resume['content'],
                "summary": response.content
            })
            print(f"Result for {resume['filename']}: MATCH\n")
        else:
            print(f"Result for {resume['filename']}: NO MATCH\n")

    return {"screened_candidates": screened_candidates}

# --- Agent 3: Candidate Evaluator ---
def evaluate_candidates(state: Dict, llm: ChatAnthropic) -> Dict:
    """
    Performs a detailed evaluation of the screened candidates.
    """
    print("--- Running Candidate Evaluator Agent ---")
    job_analysis = state.get('job_analysis', '')
    screened_candidates = state.get('screened_candidates', [])
    
    if not screened_candidates:
        return {"evaluated_candidates": []}

    evaluated_candidates = []
    for candidate in screened_candidates:
        print(f"Evaluating candidate: {candidate['filename']}")
        
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content="You are a senior hiring manager. Provide a detailed evaluation of the candidate based on their resume and the job criteria. Assess their strengths, weaknesses, and overall suitability for the role. Provide a score out of 100."),
            HumanMessage(content=f"**Job Criteria:**\n{job_analysis}\n\n**Candidate's Resume:**\n{candidate['content']}")
        ])
        
        chain = prompt | llm
        response = chain.invoke({})
        
        evaluated_candidates.append({
            "filename": candidate['filename'],
            "evaluation": response.content
        })
        print(f"Evaluation for {candidate['filename']} complete.\n")

    return {"evaluated_candidates": evaluated_candidates}

# --- Agent 4: Hiring Manager (Ranker) ---
def rank_candidates(state: Dict, llm: ChatAnthropic) -> Dict:
    """
    Ranks the candidates and provides a final summary.
    """
    print("--- Running Hiring Manager Agent for Final Ranking ---")
    evaluated_candidates = state.get('evaluated_candidates', [])
    
    if not evaluated_candidates:
        return {"final_ranking": "No suitable candidates found."}

    evaluation_summaries = "\n\n".join(
        [f"**Candidate: {c['filename']}**\n{c['evaluation']}" for c in evaluated_candidates]
    )

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="You are the final decision-maker. Based on the detailed evaluations provided, rank the candidates from most to least suitable for the role. Provide a clear, ranked list with a brief justification for each candidate's position."),
        HumanMessage(content=f"Here are the candidate evaluations:\n\n{evaluation_summaries}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({})
    
    final_ranking = response.content
    print("--- Final Ranking Complete ---")
    return {"final_ranking": final_ranking}