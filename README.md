# AI-Powered Recruitment Workflow with LangGraph

This project uses **LangGraph** to build a workflow for automating the recruitment process. The system leverages multiple, specialized AI agents that collaborate as nodes in a stateful graph to analyze job requirements, screen resumes, and identify the top candidates for a given role.

## Project Overview

The goal of this project is to create a robust and customizable automated pipeline for the initial stages of recruitment. By using LangGraph, we model the hiring process as a state machine. This allows for complex workflows, conditional transitions, and the ability to easily incorporate human-in-the-loop feedback, making the system more powerful than a simple sequential process.

## How It Works

The system is defined as a graph where each node represents a specialized agent or a specific function. The state of the graph, which includes information like the job analysis, candidate evaluations, and ranked lists, is passed between nodes.

1.  **State Definition**: We first define a `GraphState` that holds all the data that will be passed and modified throughout the workflow. This includes the job description, a list of CVs, analysis results, and candidate rankings.

2.  **Nodes (The Agents)**: Each core step in the process is a node in our graph:
    * **Job Analyst Node**: This node is responsible for meticulously analyzing the provided job description. It identifies key responsibilities, required skills (technical and soft), and essential qualifications, and updates the graph's state.
    * **CV Screener Node**: This node takes the job analysis from the state and systematically screens a directory of resumes. It extracts relevant information and performs an initial match, updating the state with a list of screened candidates.
    * **Candidate Evaluator Node**: For each promising candidate, this node conducts a more in-depth analysis. It assesses experience and skills, providing a detailed summary and updating the state with these evaluations.
    * **Hiring Manager Node**: This final node reviews the comprehensive evaluations and compiles a ranked list of the top candidates, along with a justification for each ranking. This becomes the final output of the graph.

3.  **Edges**: The edges define the flow of control. In our initial setup, we will have a sequential flow, but LangGraph's architecture makes it easy to add conditional edges (e.g., "if a candidate's score is above a certain threshold, proceed to the next evaluation; otherwise, end").

## Project Structure

Your project will be organized into the following files and directories:

```
/
├── 📂 cvs/
│   ├── resume1.pdf
│   └── resume2.pdf
├── job_description.txt
├── main.py
├── agents.py
├── tools.py
└── requirements.txt
```

## Getting Started

### Prerequisites

-   Python 3.8 or higher
-   An Anthropic API key

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    Create a `.env` file in the root of the project and add your Anthropic API key:
    ```
    ANTHROPIC_API_KEY="your-anthropic-api-key"
    ```

## Usage

1.  Add the job description to `job_description.txt`.
2.  Place the candidate resumes in the `cvs/` directory.
3.  Run the main application:
    ```bash
    python main.py
    ```

The application will then execute the graph, and you will see the final ranked list of candidates in your console.