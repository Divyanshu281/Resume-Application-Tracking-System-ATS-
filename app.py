import os
import io
import base64
from dotenv import load_dotenv

import streamlit as st
from PIL import Image
import google.generativeai as genai

# Load API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file. Please add it.")
genai.configure(api_key=api_key)

# ======================
# Convert PDF → Base64
# ======================
def convert_pdf_to_base64(uploaded_file):
    pdf_bytes = uploaded_file.read()
    encoded = base64.b64encode(pdf_bytes).decode()
    return encoded


# ======================
# Gemini Model Call
# ======================
def ask_gemini(prompt, pdf_base64, job_desc):
    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        [
            prompt,
            {"mime_type": "application/pdf", "data": pdf_base64},
            f"JOB DESCRIPTION:\n{job_desc}",
        ]
    )
    return response.text


# ======================
# Streamlit UI
# ======================
st.set_page_config(page_title="ATS Resume Expert", layout="wide")
st.title("📄 AI-Powered ATS Resume Checker")
st.write("Upload your resume and compare it with a job description.")

job_desc = st.text_area("Paste Job Description:", height=200)

uploaded_pdf = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

if uploaded_pdf:
    st.success("PDF uploaded successfully!")

# PROMPTS
eval_prompt = """
You are an experienced Technical Human Resource Manager,your task is to review the provided resume against the job description. 
  Please share your professional evaluation on whether the candidate's profile aligns with the role. 
 Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""

score_prompt = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then keywords missing and last final thoughts.
"""

# Buttons
col1, col2 = st.columns(2)

with col1:
    evaluate_btn = st.button("🔍 Evaluate Resume")

with col2:
    score_btn = st.button("📊 ATS Match Score")


# ======================
# Actions
# ======================
if evaluate_btn:
    if not uploaded_pdf:
        st.error("Upload a resume first.")
    else:
        pdf_base64 = convert_pdf_to_base64(uploaded_pdf)
        resp = ask_gemini(eval_prompt, pdf_base64, job_desc)
        st.subheader("📝 Resume Evaluation")
        st.write(resp)

if score_btn:
    if not uploaded_pdf:
        st.error("Upload a resume first.")
    else:
        pdf_base64 = convert_pdf_to_base64(uploaded_pdf)
        resp = ask_gemini(score_prompt, pdf_base64, job_desc)
        st.subheader("📊 ATS Match Result")
        st.write(resp)
