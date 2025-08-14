import os
from pypdf import PdfReader
from typing import List, Dict

def read_job_description(filepath: str = "job_description.txt") -> str:
    """
    Reads the content of the job description file.

    Args:
        filepath (str): The path to the job description file.

    Returns:
        str: The content of the job description.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return "Error: Job description file not found."
    except Exception as e:
        return f"An error occurred: {e}"

def read_resumes(directory: str = "cvs/") -> List[Dict[str, str]]:
    """
    Reads all PDF resumes from a specified directory and extracts their text.

    Args:
        directory (str): The path to the directory containing the resumes.

    Returns:
        List[Dict[str, str]]: A list of dictionaries, where each dictionary
                               represents a resume with its filename and content.
    """
    resumes = []
    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' not found.")
        return resumes

    for filename in os.listdir(directory):
        if filename.lower().endswith(".pdf"):
            filepath = os.path.join(directory, filename)
            try:
                reader = PdfReader(filepath)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() or ""
                
                if text:
                    resumes.append({"filename": filename, "content": text})
                else:
                    print(f"Warning: Could not extract text from {filename}.")

            except Exception as e:
                print(f"Error reading {filename}: {e}")

    return resumes