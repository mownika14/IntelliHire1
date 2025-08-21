import fitz  # PyMuPDF for reading PDF files
import re

# List of skill keywords to look for in the resume text
SKILL_KEYWORDS = [
    "Python", "JavaScript", "HTML", "CSS", "React", "Node.js", "Java", 
    "Django", "Flask", "SQL", "Machine Learning", "Deep Learning", "AWS", 
    "Azure", "Docker", "Kubernetes", "CI/CD", "Git", "Linux", "TensorFlow", 
    "MySQL", "PostgreSQL", "Vue.js", "TypeScript", "Angular", "SQL", 
    "R", "Power BI", "Data Analysis", "Statistics", "Jenkins", "Tableau"
]

def extract_text_from_pdf(pdf_path):
    """Extracts text from a PDF file using PyMuPDF."""
    text = ""
    try:
        doc = fitz.open(pdf_path)
        for page in doc:
            text += page.get_text()
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_skills_from_text(text, skill_keywords):
    """Extracts matching skills from the provided text."""
    extracted_skills = []
    
    # Convert text to lowercase for case-insensitive matching
    text = text.lower()

    for skill in skill_keywords:
        # Use word boundaries to ensure we match whole words (e.g., "Python" but not "Pythonic")
        if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text):
            extracted_skills.append(skill)
    
    return extracted_skills

def process_resume(resume_path):
    """Processes the resume to extract skills."""
    # Step 1: Extract text from the resume (PDF format)
    text = extract_text_from_pdf(resume_path)
    
    # If no text is extracted, handle it appropriately (e.g., return an empty list or an error message)
    if not text:
        print("No text extracted from the resume.")
        return []

    # Step 2: Extract skills based on the skill keywords list
    skills = extract_skills_from_text(text, SKILL_KEYWORDS)

    return skills
