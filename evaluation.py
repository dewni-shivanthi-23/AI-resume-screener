# import os
# from dotenv import load_dotenv
# import json

# # Load .env variables
# load_dotenv()

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# # Get API key from environment variable
# # openai.api_key = os.getenv("OPENAI_API_KEY")

# def evaluate_resume_with_groq(resume_text, job_description):
#     """
#     Uses OpenAI GPT to generate evaluation scores, emojis, and actionable feedback.
#     """
#     prompt = f"""
#     You are an expert career coach. Evaluate the following resume against the given job description.
#     Provide:
#     1. Skills Match (score out of 5 with ✅, ⚠️, ❌)
#     2. Experience Relevance (score out of 5 with emojis)
#     3. Education Fit (score out of 5 with emojis)
#     4. Overall (score out of 5 with emojis)
#     5. Actionable feedback for improvement

#     Resume Text:
#     {resume_text}

#     Job Description:
#     {job_description}

#     Format your response as JSON:
#     {{
#         "Skills Match": "score + emoji",
#         "Experience Relevance": "score + emoji",
#         "Education Fit": "score + emoji",
#         "Overall": "score + emoji",
#         "Feedback": "detailed suggestions"
#     }}
#     """

#     response = openai.ChatCompletion.create(
#         model="gpt-3.5-turbo",
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0.7,
#         max_tokens=500
#     )

#     result_text = response['choices'][0]['message']['content']

#     try:
#         evaluation = json.loads(result_text)
#     except:
#         evaluation = {"Skills Match": "N/A", "Experience Relevance": "N/A",
#                       "Education Fit": "N/A", "Overall": "N/A", "Feedback": result_text}

#     return evaluation

import os
from groq import Groq
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Get Groq API key from environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize the Groq client
client = Groq(api_key=GROQ_API_KEY)

# def evaluate_resume_with_groq(resume_text, job_description):
#     """
#     Uses Groq LLM to evaluate a resume against a job description.
#     Returns structured JSON with evaluation metrics and feedback.
#     """
#     prompt = f"""
#     You are an expert career coach. Evaluate the following resume against the given job description.
#     Provide:
#     1. Skills Match (score out of 5 with ✅, ⚠️, ❌)
#     2. Experience Relevance (score out of 5 with emojis)
#     3. Education Fit (score out of 5 with emojis)
#     4. Overall (score out of 5 with emojis)
#     5. Actionable feedback for improvement

#     Resume Text:
#     {resume_text}

#     Job Description:
#     {job_description}

#     Format your response as JSON:
#     {{
#         "Skills Match": "score + emoji",
#         "Experience Relevance": "score + emoji",
#         "Education Fit": "score + emoji",
#         "Overall": "score + emoji",
#         "Feedback": "detailed suggestions"
#     }}
#     """

#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",  # you can use "mixtral-8x7b" or other Groq-supported model
#         messages=[
#             {"role": "system", "content": "You are a helpful AI career coach."},
#             {"role": "user", "content": prompt},
#         ],
#         temperature=0.7,
#         max_tokens=500
#     )

#     result_text = response.choices[0].message.content

#     try:
#         evaluation = json.loads(result_text)
#     except:
#         evaluation = {
#             "Skills Match": "N/A",
#             "Experience Relevance": "N/A",
#             "Education Fit": "N/A",
#             "Overall": "N/A",
#             "Feedback": result_text
#         }

#     return evaluation

# import random

# def evaluate_resume_with_groq(resume_text, job_description):
#     """
#     Mock AI evaluation function that returns consistent numeric scores.
#     Replace this logic later with your real LLM call (e.g., Groq or OpenAI API).
#     """

#     # Example simple keyword-based scoring logic
#     def score_section(section_keywords):
#         matches = sum(1 for kw in section_keywords if kw.lower() in resume_text.lower())
#         return min(100, (matches / len(section_keywords)) * 100)

#     skills_keywords = ["python", "machine learning", "sql", "api", "react", "node", "docker"]
#     exp_keywords = ["project", "team", "developed", "implemented", "deployed"]
#     edu_keywords = ["bachelor", "degree", "university", "computer science", "software"]

#     skills_score = score_section(skills_keywords)
#     experience_score = score_section(exp_keywords)
#     education_score = score_section(edu_keywords)
#     overall_score = round((skills_score + experience_score + education_score) / 3, 2)

#     # Basic feedback
#     feedback = (
#         f"Your resume has strong alignment with {int(overall_score)}% of the job description. "
#         f"Skills Match: {int(skills_score)}%, Experience Relevance: {int(experience_score)}%, "
#         f"Education Fit: {int(education_score)}%. "
#         "Consider adding more measurable project outcomes to improve overall score."
#     )

#     return {
#         "Skills Match": int(skills_score),
#         "Experience Relevance": int(experience_score),
#         "Education Fit": int(education_score),
#         "Overall": int(overall_score),
#         "Feedback": feedback
#     }


# def evaluate_resume_with_groq(resume_text, job_description):
#     """
#     AI-like evaluation function for resume screening.
#     Returns numeric scores for visualization and feedback.
#     """

#     evaluation = {
#         "Skills Match": 0,
#         "Experience Relevance": 0,
#         "Education Fit": 0,
#         "Overall": 0,
#         "Feedback": ""
#     }

#     # Convert to lowercase for keyword matching
#     resume_lower = resume_text.lower()
#     jd_lower = job_description.lower()

#     # Common keywords to score
#     skill_keywords = ["python", "java", "react", "node", "machine learning", "sql", "cloud", "api"]
#     edu_keywords = ["bachelor", "master", "degree", "university", "computer science", "engineering"]
#     exp_keywords = ["project", "internship", "experience", "developed", "implemented"]

#     # Count keyword matches
#     skill_score = sum(1 for word in skill_keywords if word in resume_lower)
#     exp_score = sum(1 for word in exp_keywords if word in resume_lower)
#     edu_score = sum(1 for word in edu_keywords if word in resume_lower)

#     # Convert counts to 0–100 scale
#     evaluation["Skills Match"] = min(skill_score * 15, 100)
#     evaluation["Experience Relevance"] = min(exp_score * 20, 100)
#     evaluation["Education Fit"] = min(edu_score * 25, 100)
#     evaluation["Overall"] = round(
#         (evaluation["Skills Match"] + evaluation["Experience Relevance"] + evaluation["Education Fit"]) / 3, 2
#     )

#     # Generate meaningful feedback
#     feedback = []
#     if evaluation["Skills Match"] < 50:
#         feedback.append("Add more relevant technical skills that align with the job description.")
#     if evaluation["Experience Relevance"] < 50:
#         feedback.append("Include more detailed experience or project examples related to this role.")
#     if evaluation["Education Fit"] < 50:
#         feedback.append("Highlight your educational qualifications more clearly.")
#     if evaluation["Overall"] > 80:
#         feedback.append("Your resume is strong and well-matched to the job!")
#     elif evaluation["Overall"] > 60:
#         feedback.append("Your resume fits fairly well, but there’s room for improvement.")
#     else:
#         feedback.append("Your resume needs improvement to match the job requirements.")

#     evaluation["Feedback"] = " ".join(feedback)

#     return evaluation

# from groq import Groq
# import json
# import os

# def evaluate_resume_with_groq(resume_text, job_description):
#     """
#     Uses Groq LLM to evaluate resume relevance and return numeric scores + feedback.
#     """

#     # Initialize Groq client
#     client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#     # Construct prompt
#     prompt = f"""
#     You are an expert HR recruiter and ATS system.
#     Evaluate the following resume against the provided job description.

#     Return your response **strictly as JSON** in this format:
#     {{
#       "Skills Match": (number 0–100),
#       "Experience Relevance": (number 0–100),
#       "Education Fit": (number 0–100),
#       "Overall": (number 0–100),
#       "Feedback": "Detailed professional feedback in 3–5 sentences"
#     }}

#     Resume Text:
#     {resume_text[:5000]}

#     Job Description:
#     {job_description[:2000]}
#     """

#     # Query the LLM
#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",   # You can change to "mixtral-8x7b" if preferred
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0.4
#     )

#     ai_output = response.choices[0].message.content.strip()

#     # Try to parse JSON safely
#     try:
#         evaluation = json.loads(ai_output)
#     except json.JSONDecodeError:
#         # fallback if model adds text before/after JSON
#         start = ai_output.find("{")
#         end = ai_output.rfind("}")
#         if start != -1 and end != -1:
#             evaluation = json.loads(ai_output[start:end+1])
#         else:
#             evaluation = {
#                 "Skills Match": 0,
#                 "Experience Relevance": 0,
#                 "Education Fit": 0,
#                 "Overall": 0,
#                 "Feedback": "Error: Unable to parse AI response."
#             }

#     # Ensure numeric values
#     for key in ["Skills Match", "Experience Relevance", "Education Fit", "Overall"]:
#         try:
#             evaluation[key] = float(evaluation.get(key, 0))
#         except ValueError:
#             evaluation[key] = 0

#     return evaluation

# evaluation.py
from groq import Groq
import json
import os

def evaluate_resume_with_groq(resume_text, job_description):
    """
    Uses Groq LLM to evaluate resume relevance and return numeric scores, detailed sections, and feedback.
    """

    # Initialize Groq client
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    # Construct prompt
    prompt = f"""
    You are an expert HR recruiter and ATS system.
    Evaluate the following resume against the provided job description.

    Return your response strictly as JSON in this format:
    {{
      "Skills Match": (number 0–100),
      "Experience Relevance": (number 0–100),
      "Education Fit": (number 0–100),
      "Overall": (number 0–100),
      "Skills Details": "List the key skills extracted from resume relevant to the job",
      "Experience Details": "Summarize the relevant work experience",
      "Education Details": "Summarize the educational qualifications relevant to the job",
      "Feedback": "Detailed professional feedback in 3–5 sentences"
    }}

    Resume Text:
    {resume_text[:5000]}

    Job Description:
    {job_description[:2000]}
    """

    # Query the LLM
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # or "mixtral-8x7b"
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    ai_output = response.choices[0].message.content.strip()

    # Try to parse JSON safely
    try:
        evaluation = json.loads(ai_output)
    except json.JSONDecodeError:
        # fallback if model adds text before/after JSON
        start = ai_output.find("{")
        end = ai_output.rfind("}")
        if start != -1 and end != -1:
            evaluation = json.loads(ai_output[start:end+1])
        else:
            evaluation = {
                "Skills Match": 0,
                "Experience Relevance": 0,
                "Education Fit": 0,
                "Overall": 0,
                "Skills Details": "N/A",
                "Experience Details": "N/A",
                "Education Details": "N/A",
                "Feedback": "Error: Unable to parse AI response."
            }

    # Ensure numeric values
    for key in ["Skills Match", "Experience Relevance", "Education Fit", "Overall"]:
        try:
            evaluation[key] = float(evaluation.get(key, 0))
        except ValueError:
            evaluation[key] = 0

    # Ensure textual fields exist
    for key in ["Skills Details", "Experience Details", "Education Details", "Feedback"]:
        if key not in evaluation:
            evaluation[key] = "N/A"

    return evaluation



