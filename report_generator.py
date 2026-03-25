# from fpdf import FPDF

# def generate_pdf_report(resume_text, job_description, similarity_score, evaluation, feedback, filename="reports/resume_report.pdf"):
#     pdf = FPDF()
#     pdf.add_page()
#     pdf.set_font("Arial", "B", 16)
#     pdf.cell(0, 10, "AI-Powered Resume Evaluation Report", ln=True, align="C")

#     pdf.set_font("Arial", "", 12)
#     pdf.ln(10)
#     pdf.cell(0, 10, f"Resume-Job Similarity: {similarity_score}%", ln=True)

#     pdf.ln(5)
#     pdf.multi_cell(0, 10, "Job Description:\n" + job_description)
#     pdf.ln(5)
#     pdf.multi_cell(0, 10, "Resume Extracted Text:\n" + resume_text[:500] + "...")

#     pdf.ln(5)
#     pdf.cell(0, 10, "Evaluation:", ln=True)
#     for key in ["Skills Match", "Experience Relevance", "Education Fit", "Overall"]:
#         pdf.cell(0, 10, f"{key}: {evaluation.get(key)}", ln=True)

#     pdf.ln(5)
#     pdf.multi_cell(0, 10, "Feedback:\n" + feedback)

#     pdf.output(filename)
#     return filename

# import os
# import re
# from fpdf import FPDF

# class PDF(FPDF):
#     def __init__(self):
#         super().__init__()
#         # Try to use a Unicode-compatible font if available
#         if os.path.exists("DejaVuSans.ttf"):
#             self.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
#             self.set_font("DejaVu", "", 12)
#             self.using_unicode_font = True
#         else:
#             # Fall back to default font if DejaVuSans.ttf not found
#             self.set_font("Arial", "", 12)
#             self.using_unicode_font = False

#     def safe_text(self, text):
#         """Clean or safely encode text for PDF output."""
#         if self.using_unicode_font:
#             return text  # Unicode-safe
#         else:
#             # Remove emojis and unsupported symbols for Latin-1 fonts
#             return re.sub(r'[^\x00-\x7F]+', '', text)


# def generate_pdf_report(resume_text, job_description, similarity_score, evaluation, feedback):
#     pdf = PDF()
#     pdf.add_page()

#     pdf.cell(0, 10, pdf.safe_text("AI-Powered Resume Evaluation"), ln=True)
#     pdf.ln(10)

#     pdf.multi_cell(0, 10, pdf.safe_text(f"Similarity Score: {similarity_score}"))
#     pdf.ln(5)

#     pdf.multi_cell(0, 10, pdf.safe_text(f"Skills Match: {evaluation.get('Skills Match', '')}"))
#     pdf.multi_cell(0, 10, pdf.safe_text(f"Experience Relevance: {evaluation.get('Experience Relevance', '')}"))
#     pdf.multi_cell(0, 10, pdf.safe_text(f"Education Fit: {evaluation.get('Education Fit', '')}"))
#     pdf.multi_cell(0, 10, pdf.safe_text(f"Overall: {evaluation.get('Overall', '')}"))
#     pdf.ln(5)

#     pdf.multi_cell(0, 10, pdf.safe_text(f"Feedback: {feedback}"))
#     pdf.ln(10)

#     filename = "resume_evaluation_report.pdf"
#     pdf.output(filename, "F")

#     return filename

import re
from fpdf import FPDF

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_font("Arial", "", 12)  # default font, Latin-1 safe

    def clean_text(self, text):
        """
        Remove emojis and non-ASCII characters for Latin-1 safe output.
        """
        if text is None:
            return ""
        return re.sub(r'[^\x00-\x7F]+', '', text)  # remove all non-ASCII chars


def generate_pdf_report(resume_text, job_description, similarity_score, evaluation, feedback):
    pdf = PDF()
    pdf.add_page()

    pdf.cell(0, 10, pdf.clean_text("AI-Powered Resume Evaluation"), ln=True)
    pdf.ln(10)

    pdf.multi_cell(0, 10, pdf.clean_text(f"Similarity Score: {similarity_score}"))
    pdf.ln(5)

    pdf.multi_cell(0, 10, pdf.clean_text(f"Skills Match: {evaluation.get('Skills Match', '')}"))
    pdf.multi_cell(0, 10, pdf.clean_text(f"Experience Relevance: {evaluation.get('Experience Relevance', '')}"))
    pdf.multi_cell(0, 10, pdf.clean_text(f"Education Fit: {evaluation.get('Education Fit', '')}"))
    pdf.multi_cell(0, 10, pdf.clean_text(f"Overall: {evaluation.get('Overall', '')}"))
    pdf.ln(5)

    pdf.multi_cell(0, 10, pdf.clean_text(f"Feedback: {feedback}"))
    pdf.ln(10)

    filename = "resume_evaluation_report.pdf"
    pdf.output(filename, "F")

    return filename
