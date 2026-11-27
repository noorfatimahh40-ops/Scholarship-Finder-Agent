import streamlit as st
from agent_gemini import run_agent

st.set_page_config(page_title="Scholarship Finder Agent")
st.title("🎓 Scholarship Finder Agent")
st.write("Enter your profile and I will find scholarships for you!")

with st.form("profile"):
    degree = st.text_input("Degree", "BS Computer Science")
    cgpa = st.text_input("CGPA", "3.2")
    city = st.text_input("City", "Lahore")
    goal = st.text_input("Goal", "Masters abroad")
    extra = st.text_input("Extra (work experience, IELTS score)")
    go = st.form_submit_button("Find scholarships")

if go:
    profile = f"{degree}, CGPA {cgpa}, {city}, {goal}, {extra}"
    with st.spinner("The agent is searching the web (this may take a while)..."):
        result = run_agent(profile)
    st.markdown(result)
    st.warning("Always double-check deadlines on the official website.")