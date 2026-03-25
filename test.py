# test.py
from resume_processing import extract_text_from_pdf
from preprocessing import clean_text
from similarity import calculate_similarity
from evaluation import evaluate_resume_with_groq

# === 1️⃣ Load a sample resume ===
resume_path = "resumes/sample_resume.pdf"  # Make sure this file exists

print("Extracting text from resume...")
resume_text = extract_text_from_pdf(resume_path)
print(f"Extracted {len(resume_text)} characters.\n")

# === 2️⃣ Clean text ===
cleaned_resume = clean_text(resume_text)
job_description = """
We are hiring a Software Engineer skilled in Python, machine learning, 
and backend development using Node.js and MongoDB. Experience with cloud 
technologies is a plus.
"""
cleaned_jd = clean_text(job_description)

# === 3️⃣ Calculate similarity ===
similarity_score = calculate_similarity(cleaned_resume, cleaned_jd)
print(f"🔍 Similarity Score: {similarity_score}%\n")

# === 4️⃣ Evaluate using Groq LLM ===
print("Running AI evaluation (this might take a few seconds)...")
evaluation = evaluate_resume_with_groq(cleaned_resume, cleaned_jd)

# === 5️⃣ Show structured output ===
print("\n=== Evaluation Results ===")
for key, value in evaluation.items():
    print(f"{key}: {value}")
