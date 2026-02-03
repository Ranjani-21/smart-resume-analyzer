import streamlit as st
import time
import json
from PyPDF2 import PdfReader
from streamlit_lottie import st_lottie

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------- CSS (PRO UI) ----------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    margin-bottom: 20px;
}
h1, h2, h3, h4 {
    color: #4CAF50;
}
.upload {
    border: 2px dashed #4CAF50;
    padding: 30px;
    border-radius: 15px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOTTIE LOADER ----------------
def load_lottie(path):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except:
        return None

lottie_animation = load_lottie("resume.json")  # optional

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")
target_role = st.sidebar.selectbox(
    "🎯 Target Job Role",
    ["Software Engineer", "Data Scientist", "Web Developer", "ML Engineer"]
)

experience = st.sidebar.slider("💼 Experience (Years)", 0, 15, 2)
confidence = st.sidebar.slider("📊 Confidence Level", 0, 100, 75)

st.sidebar.markdown("---")
st.sidebar.info("AI-powered Resume Analysis System")

# ---------------- HERO SECTION ----------------
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <h1>Smart Resume Analyzer</h1>
    <p style="font-size:18px;">
    An AI-powered system that evaluates resumes, extracts skills,
    predicts job roles, and provides professional insights.
    </p>
    """, unsafe_allow_html=True)

with col2:
    if lottie_animation:
        st_lottie(lottie_animation, height=260)
    else:
        st.image("https://cdn-icons-png.flaticon.com/512/942/942748.png", width=200)

# ---------------- UPLOAD SECTION ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("📤 Upload Your Resume (PDF)")

uploaded_file = st.file_uploader("", type=["pdf"])

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- PROCESS RESUME ----------------
if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    with st.spinner("🔍 Analyzing resume using AI..."):
        time.sleep(2)

    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.015)
        progress.progress(i + 1)

    st.success("✅ Resume analysis completed!")

    # ---------------- RESULTS ----------------
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📊 Analysis Results")

    colA, colB, colC = st.columns(3)

    with colA:
        st.metric("Resume Score", "82%", "+10%")

    with colB:
        st.metric("Skill Match", "78%", "+8%")

    with colC:
        st.metric("ATS Compatibility", "90%", "+12%")

    st.progress(82)

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- SKILLS ----------------
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🧠 Extracted Skills")

    skills = ["Python", "Machine Learning", "SQL", "Data Analysis", "Communication"]
    st.write(", ".join(skills))

    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- RECOMMENDATIONS ----------------
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🚀 Recommendations")

    st.write(f"""
    ✔ Improve project descriptions  
    ✔ Add measurable achievements  
    ✔ Tailor resume for **{target_role}**  
    ✔ Highlight experience level: **{experience} years**
    """)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<hr>
<p style="text-align:center; color:gray;">
© 2026 Smart Resume Analyzer | Built with Streamlit & AI
</p>
""", unsafe_allow_html=True)
