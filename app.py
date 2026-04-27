# RUN CODE: py -m streamlit run app.py

import streamlit as st
import PyPDF2
import docx
from skills import skills_db

# AI imports
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------ TEXT EXTRACTION ------------------

def extract_text_from_pdf(file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    return " ".join(text).lower()

# ------------------ AI SIMILARITY ------------------

def calculate_similarity(resume_text, skills):
    skill_text = " ".join(skills)

    enhanced_skill_text = skill_text + " data science machine learning analysis modeling python"

    corpus = [resume_text, enhanced_skill_text]

    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform(corpus)

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    return round(similarity * 100, 2)

# ------------------ ANALYSIS ------------------

def analyze_resume(text):
    results = {}

    for role, skills in skills_db.items():
        found_skills = []
        skill_weights = {}

        # Balanced weighting
        for skill in skills:
            if skill in ["python", "machine learning", "deep learning"]:
                skill_weights[skill] = 1.5
            else:
                skill_weights[skill] = 1

        total_weight = sum(skill_weights.values())
        matched_weight = 0

        for skill in skills:
            if skill in text:
                found_skills.append(skill)
                matched_weight += skill_weights[skill]

        missing_skills = list(set(skills) - set(found_skills))

        keyword_score = (matched_weight / total_weight) * 100
        similarity_score = calculate_similarity(text, skills)

        final_score = round((0.7 * keyword_score) + (0.3 * similarity_score), 2)

        results[role] = {
            "matched": found_skills,
            "missing": missing_skills,
            "score": final_score,
            "keyword_score": round(keyword_score, 2),
            "similarity_score": similarity_score
        }

    return results

# ------------------ SUGGESTIONS ------------------

def generate_suggestions(text, results):
    suggestions = []

    best_role = max(results, key=lambda x: results[x]['score'])
    best_score = results[best_role]['score']
    missing = results[best_role]["missing"]

    if missing:
        suggestions.append(f"For {best_role}, focus on improving: {', '.join(missing[:3])}")

    if "project" not in text:
        suggestions.append("Add 2–3 strong projects to showcase practical skills.")

    if "internship" not in text:
        suggestions.append("Include internship or real-world experience.")

    if "certification" not in text:
        suggestions.append("Add certifications to improve your profile.")

    if best_score > 80:
        suggestions.append("Excellent resume! You are highly suitable for this role.")
    elif best_score > 60:
        if missing:
            suggestions.append(f"Good profile. To improve further, focus on: {', '.join(missing[:3])}")
        else:
            suggestions.append("Strong profile. Consider adding advanced projects or certifications.")
    else:
        suggestions.append("Your resume needs improvement. Focus on core skills and projects.")

    if len(text) < 1200:
        suggestions.append("Your resume is short. Add more detailed descriptions.")

    return suggestions

# ------------------ UI ------------------

st.set_page_config(page_title="Resume Analyzer AI", layout="centered")

st.title("🧠 Resume Analyzer AI")
st.markdown("### 🚀 AI-Powered Resume Analysis using NLP & Machine Learning")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

if uploaded_file is not None:

    # Extract text
    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = extract_text_from_docx(uploaded_file)

    st.markdown("---")
    st.subheader("🏆 Top 3 Matching Roles")

    results = analyze_resume(resume_text)

    # Sort roles by score
    sorted_roles = sorted(results.items(), key=lambda x: x[1]['score'], reverse=True)
    top_roles = sorted_roles[:3]

    # Display top roles
    for role, data in top_roles:
        st.markdown(f"### 🎯 {role}")

        display_score = round(data['score'], 2)

        st.write(f"**Final ATS Score:** {display_score}%")
        st.write(f"📌 Keyword Match: {data['keyword_score']}%")
        st.write(f"🤖 AI Similarity: {data['similarity_score']}%")

        # Matched Skills
        st.write("✅ Matched Skills:")
        if data['matched']:
            st.write(", ".join(data['matched']))
        else:
            st.write("None")

        # Missing Skills
        st.write("❌ Missing Skills:")
        if data['missing']:
            st.write(", ".join(data['missing']))
        else:
            st.success("No missing skills! Excellent match 🎯")

        st.progress(int(display_score))

    # Best role
    best_role = sorted_roles[0][0]
    best_score = sorted_roles[0][1]['score']

    st.success(f"🏆 Best Matched Role: {best_role}")

    # Suggestions
    st.subheader("💡 Suggestions")
    suggestions = generate_suggestions(resume_text, results)

    for s in suggestions:
        st.write(f"- {s}")