import streamlit as st
import pypdf
import ollama

st.set_page_config(page_title="AI Interview Coach", layout="centered")

st.title("AI Interview Coach")
st.write("Upload your resume and optionally paste a job description for more targeted interview prep.")

resume_file = st.file_uploader("Upload your resume PDF", type=["pdf"])
job_description = st.text_area("Paste the job description here")

def extract_text_from_pdf(file):
    reader = pypdf.PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

if st.button("Generate Interview Prep"):
    if resume_file is None:
        st.error("Please upload your resume PDF.")
    else:
        with st.spinner("Reading resume and generating interview prep..."):

            resume_text = extract_text_from_pdf(resume_file)

            if job_description.strip() == "":
                prompt = f"""
You are an AI interview coach.

Use this resume to prepare the candidate for general job interviews.

Resume:
{resume_text}

Give me:
1. A short candidate summary
2. 10 likely interview questions
3. Strong sample answers based on the resume
4. 5 STAR-format interview answers
5. Technical skills the candidate should review
6. Strengths the candidate should highlight
7. Weaknesses or gaps the candidate should prepare for
8. Questions the candidate should ask the interviewer
9. A 1-day interview prep checklist
"""
            else:
                prompt = f"""
You are an AI interview coach.

Use this resume and job description to prepare the candidate for this specific role.

Resume:
{resume_text}

Job Description:
{job_description}

Give me:
1. A short candidate summary for this role
2. 10 likely interview questions for this job
3. Strong sample answers based on the resume
4. 5 STAR-format interview answers
5. Technical skills the candidate should review
6. Strengths the candidate should highlight for this job
7. Weaknesses or gaps the candidate should prepare for
8. Questions the candidate should ask the interviewer
9. A 1-day interview prep checklist
"""

            response = ollama.chat(
                model="llama3.2",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            st.subheader("Interview Prep Results")
            st.write(response["message"]["content"])