import streamlit as st
from Pdfextractor import text_extractor
import google.generativeai as genai
import os

# =============================
# CONFIGURATION
# =============================
st.set_page_config(
    page_title="SkillMatch - AI Resume Matcher",
    page_icon="📝",
    layout="wide",
)

# Title Section
st.title("📝 SkillMatch: AI-Powered Resume & Job Fit Analyzer")
st.markdown(
    """
    Welcome to **SkillMatch** 🚀  
    This AI tool helps you **match your resume with any job description** and gives you:
    - ✅ ATS Score & Keyword Match  
    - ✅ Chances of Getting Shortlisted  
    - ✅ SWOT Analysis  
    - ✅ Resume Improvement Tips  
    - ✅ Customised Resume Drafts  
    
    ---
    """
)

# =============================
# SIDEBAR SECTION
# =============================
st.sidebar.header("📂 Upload Section")

file = st.sidebar.file_uploader("Upload your Resume (PDF only)", type=["pdf"])
job_desc = st.sidebar.text_area("📄 Paste Job Description", max_chars=10000, height=250)

# Google Generative AI Setup
key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=key)
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# Extract Resume Text
resume_text = None
if file:
    resume_text = text_extractor(file)

# =============================
# MAIN LAYOUT
# =============================
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📌 Instructions")
    st.markdown(
        """
        1. Upload your **Resume (PDF)**  
        2. Paste the **Job Description**  
        3. Click **Analyze Match** below 👇  
        """
    )

    if st.button("🚀 Analyze Match", use_container_width=True):
        if job_desc and resume_text:
            prompt = f"""
            Assume you are expert in skill matching and creating profiles.
            Match the following resume with the job description provided by the user.

            Resume: {resume_text}
            Job_Description: {job_desc}

            Your output should be as follows:
            * Brief description of the applicant in 3-5 lines.
            * ATS score range with matching and non-matching keywords.
            * Chances of getting shortlisted (in percentage).
            * SWOT analysis (bulleted).
            * Resume improvement tips.
            * Create two customised resumes as per job description.
            * Prepare a one-page resume (ATS-optimized).
            * Use bullet points and tables wherever required.
            """

            with st.spinner("🔍 Analyzing your Resume..."):
                response = model.generate_content(prompt)
            st.session_state["analysis_result"] = response.text
        else:
            st.warning("⚠️ Please upload a resume and paste the job description.")

with col2:
    st.subheader("📊 AI Analysis Result")
    if "analysis_result" in st.session_state:
        st.success("✅ Analysis Completed!")
        st.write(st.session_state["analysis_result"])
    else:
        st.info("Results will appear here after analysis.")

# Footer
st.markdown(
    """
    ---
    🔗 Built with ❤️ using [Streamlit](https://streamlit.io/) & Google Generative AI  
    """
)
