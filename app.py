import streamlit as st

def score_cv(text, must_have):
    must_have = [s.strip().lower() for s in must_have.split(",") if s.strip()]
    text_low = text.lower()
    found = [s for s in must_have if s in text_low]
    missing = [s for s in must_have if s not in text_low]
    score = int((len(found) / len(must_have) * 100)) if must_have else 0
    return score, found, missing

st.title("CV Screener")
st.write("Upload CV, check if e match job skills")

job_skills = st.text_input("Must-have skills (comma separated)", "React, JavaScript")
uploaded = st.file_uploader("Upload CV (.txt)", type=["txt"])

if uploaded and st.button("Score CV"):
    text = uploaded.read().decode(errors="ignore")
    score, found, missing = score_cv(text, job_skills)
    st.metric("Score", f"{score}%")
    st.success(f"Found: {found}")
    st.error(f"Missing: {missing}")
    if score == 100:
        st.balloons()