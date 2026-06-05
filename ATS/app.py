from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import io
import base64
from PIL import Image
from pdf2image import convert_from_bytes
import google.generativeai as genai

# ---------------- CONFIGURATION ----------------

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(page_title="ATS Resume Checker", layout="wide")

# ---------------- FUNCTIONS ----------------

def get_gemini_response(input_text, pdf_content, prompt):
    model = genai.GenerativeModel("gemini-pro-vision")
    response = model.generate_content(
        [input_text, pdf_content[0], prompt]
    )
    return response.text


def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        images = convert_from_bytes(uploaded_file.read())
        first_page = images[0]

        img_byte_arr = io.BytesIO()
        first_page.save(img_byte_arr, format="JPEG")
        img_byte_arr = img_byte_arr.getvalue()

        pdf_parts = [
            {
                "mime_type": "image/jpeg",
                "data": base64.b64encode(img_byte_arr).decode("utf-8")
            }
        ]
        return pdf_parts
    else:
        raise FileNotFoundError("No file uploaded")


# ---------------- STREAMLIT UI ----------------

st.title("📄 ATS Resume Checker using Gemini AI")

st.markdown("### Job Description")
input_text = st.text_area("Paste the job description here")

uploaded_file = st.file_uploader("Upload your Resume (PDF only)", type=["pdf"])

st.markdown("### Choose an Action")

submit1 = st.button("Tell me about the resume")
submit2 = st.button("How can I improve my skills")
submit3 = st.button("Percentage match")

# ---------------- PROMPTS ----------------

prompt_resume = """
You are an ATS system.
Analyze the resume and explain:
1. Professional summary
2. Strengths
3. Weaknesses
"""

prompt_skills = """
You are a career coach.
Based on the resume and job description:
1. Suggest skills to improve
2. Recommend courses or technologies
3. Give learning roadmap
"""

prompt_match = """
You are an ATS (Applicant Tracking System).
Compare the resume with the job description and provide:
1. Percentage match
2. Missing keywords
3. Final ATS verdict
"""

# ---------------- BUTTON LOGIC ----------------

if submit1:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_text, pdf_content, prompt_resume)
        st.subheader("📄 Resume Analysis")
        st.write(response)
    else:
        st.error("Please upload a resume PDF")

elif submit2:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_text, pdf_content, prompt_skills)
        st.subheader("🛠 Skill Improvement Suggestions")
        st.write(response)
    else:
        st.error("Please upload a resume PDF")

elif submit3:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_text, pdf_content, prompt_match)
        st.subheader("📊 ATS Percentage Match")
        st.write(response)
    else:
        st.error("Please upload a resume PDF")
