import streamlit as st
from src.generator import generate_quiz

st.set_page_config(page_title="AI Sports Quiz Generator", page_icon="🏆")

st.title("🏆 AI-Powered Sports Quiz Generator")

sport = st.selectbox(
    "Choose a Sport",
    ["Cricket", "Football", "Tennis", "Basketball"]
)

difficulty = st.selectbox(
    "Choose Difficulty",
    ["Easy", "Medium", "Hard"]
)

if st.button("Generate Quiz"):
    with st.spinner("Generating quiz..."):
        quiz = generate_quiz(sport, difficulty)

    if not quiz:
        st.error("Failed to generate quiz.")
    else:
        st.success("Quiz Generated!")

        for i, q in enumerate(quiz, start=1):
            st.subheader(f"Q{i}. {q['question']}")

            options = q["options"]

            for option in options:
                st.write(f"- {option}")

            st.info(f"Correct Answer: {q['answer']}")
            st.info(f"Explanation: {q['explanation']}")
            st.divider()