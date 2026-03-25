# app.py
import streamlit as st
from resume_processing import extract_text_from_pdf
from similarity import calculate_similarity
from evaluation import evaluate_resume_with_groq
from report_generator import generate_pdf_report
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re

# Ensure folders exist
os.makedirs("resumes", exist_ok=True)
os.makedirs("reports", exist_ok=True)

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("AI-Powered Resume Screener with GROQ Feedback")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")
job_description = st.text_area("Paste the Job Description here:")

def extract_skills_frequency(skills_text):
    """Returns frequency of each skill mentioned in the skills section."""
    
    # Convert list to comma-separated string if needed
    if isinstance(skills_text, list):
        skills_text = ", ".join([str(s) for s in skills_text])
    elif not isinstance(skills_text, str):
        skills_text = str(skills_text)
    
    # Normalize text and split
    skills_list = re.split(r',|\n|;', skills_text.lower())
    skills_list = [skill.strip() for skill in skills_list if skill.strip()]
    
    freq = Counter(skills_list)
    return freq


if uploaded_file and job_description:
    resume_path = os.path.join("resumes", uploaded_file.name)
    with open(resume_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Extract resume text
    resume_text = extract_text_from_pdf(resume_path)
    st.subheader("Resume Text Extracted:")
    st.write(resume_text[:500] + "...")

    # Similarity score
    similarity_score = calculate_similarity(resume_text, job_description)
    st.subheader("ATS Similarity Score:")
    color = "green" if similarity_score >= 80 else "orange" if similarity_score >= 50 else "red"
    st.markdown(f"<h3 style='color:{color}'>{similarity_score}%</h3>", unsafe_allow_html=True)

    # Evaluation
    st.subheader("AI-Powered Resume Evaluation:")
    evaluation = evaluate_resume_with_groq(resume_text, job_description)
    st.write("Raw AI Output:", evaluation)  # Debug line to verify structure

    # --- Table with details ---
    st.subheader("Detailed Evaluation")

    # Ensure all values are strings
    skills_details = evaluation.get("Skills Details", "N/A")
    experience_details = evaluation.get("Experience Details", "N/A")
    education_details = evaluation.get("Education Details", "N/A")
    
    def ensure_string(val):
        if isinstance(val, list):
           return ", ".join([str(v) for v in val])
        return str(val)
    
    df_details = pd.DataFrame({
        "Category": ["Skills", "Experience", "Education"],
        "Details": [
            ensure_string(skills_details),
            ensure_string(experience_details),
            ensure_string(education_details)
        ]
    })
    st.dataframe(df_details, use_container_width=True)

    # # --- Skills frequency bar chart ---
    # st.subheader("📊 Skills Frequency")
    # skills_freq = extract_skills_frequency(evaluation.get("Skills Details", ""))
    # if skills_freq:
    #     df_skills = pd.DataFrame(skills_freq.items(), columns=["Skill", "Frequency"]).sort_values(by="Frequency", ascending=False)
    #     bar_fig = px.bar(
    #         df_skills,
    #         x="Skill",
    #         y="Frequency",
    #         text="Frequency",
    #         color="Skill",
    #         title="Frequency of Skills in Resume",
    #         color_discrete_sequence=px.colors.qualitative.Vivid
    #     )
    #     bar_fig.update_traces(textposition="outside")
    #     bar_fig.update_layout(yaxis_title="Frequency", xaxis_title=None, showlegend=False, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    #     st.plotly_chart(bar_fig, use_container_width=True)
    # else:
    #     st.write("No skills found to display frequency chart.")

    # --- Bar Chart: Evaluation Overview ---
    st.subheader("Evaluation Overview")

    df_eval = pd.DataFrame([
        {"Criteria": "Skills Match", "Score": evaluation.get("Skills Match", 0)},
        {"Criteria": "Experience Relevance", "Score": evaluation.get("Experience Relevance", 0)},
        {"Criteria": "Education Fit", "Score": evaluation.get("Education Fit", 0)},
        {"Criteria": "Overall", "Score": evaluation.get("Overall", 0)}
    ])

    df_eval = df_eval[df_eval["Criteria"] != "Overall"]

    bar_fig = px.bar(
        df_eval,
        x="Criteria",
        y="Score",
        color="Criteria",
        text="Score",
        color_discrete_sequence=["#4CAF50", "#2196F3", "#FFC107", "#9C27B0"],
        title="Resume Evaluation Scores"
    )

    bar_fig.update_traces(texttemplate="%{text}%", textposition="outside")
    bar_fig.update_layout(
        yaxis=dict(range=[0, 100], title="Score (%)"),
        xaxis_title=None,
        title_x=0.5,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        height=400,  # reduce overall height
        width=800,   # reduce width
        margin=dict(l=40, r=40, t=60, b=60),
        showlegend=False
    )

    st.plotly_chart(bar_fig, use_container_width=True)

    # --- Gauge chart for overall score ---
    st.subheader("Overall Resume Performance")
    gauge_fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=evaluation.get("Overall", 0),
        title={'text': "Overall Score"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#4CAF50"},
            'steps': [
                {'range': [0, 50], 'color': "#FF5252"},
                {'range': [50, 80], 'color': "#FFC107"},
                {'range': [80, 100], 'color': "#4CAF50"}
            ],
        }
    ))
    gauge_fig.update_layout(height=350, margin=dict(t=50, b=0))
    st.plotly_chart(gauge_fig, use_container_width=True)

    # --- Feedback ---
    # st.subheader("💬 AI Feedback:")
    # st.write(evaluation.get("Feedback", "No feedback available."))

    # --- PDF Report ---
    pdf_file = generate_pdf_report(
        resume_text,
        job_description,
        similarity_score,
        evaluation,
        evaluation.get("Feedback", "")
    )

    st.download_button(
        label="📄 Download Evaluation Report",
        data=open(pdf_file, "rb").read(),
        file_name=os.path.basename(pdf_file),
        mime="application/pdf"
    )














