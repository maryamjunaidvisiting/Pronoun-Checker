import streamlit as st

st.set_page_config(page_title="Pronoun Accuracy Test", layout="centered")

# Graduate‑level pronoun test (12 sentences)
sentences = [
    ("Each of the researchers submitted ___ proposal before the deadline.", "his or her"),
    ("The committee disagreed among ___ about the final recommendation.", "themselves"),
    ("Neither the student nor the supervisors completed ___ portion of the report.", "their"),
    ("The team presented ___ findings confidently.", "its"),
    ("Every participant must ensure that ___ data is accurate.", "his or her"),
    ("The jury was divided in ___ decision.", "its"),
    ("Both the interns completed ___ assignments early.", "their"),
    ("If anyone needs additional time, ___ should inform the instructor.", "he or she"),
    ("The organization revised ___ policy last year.", "its"),
    ("The panel members expressed ___ opinions freely.", "their"),
    ("Each theory has ___ own limitations.", "its"),
    ("Neither the writers nor the editor changed ___ stance.", "his or her"),
]

st.title("Graduate-Level Pronoun Accuracy Assessment")

st.write("""This tool evaluates your ability to use **correct academic pronouns** in graduate‑level writing.
You will complete **12 sentences**, receive corrections, and view your score at the end.""")

# Ask for student information
name = st.text_input("Enter your full name:")
roll = st.text_input("Enter your roll number:")

if not name or not roll:
    st.warning("Please enter your name and roll number to begin.")
    st.stop()

st.header("Pronoun Test")

responses = []
score = 0

with st.form("pronoun_test"):
    st.write("Fill in the correct pronoun for each sentence.")
    user_answers = []
    for i, (sentence, correct) in enumerate(sentences, start=1):
        ans = st.text_input(f"{i}. {sentence}")
        user_answers.append(ans)

    submitted = st.form_submit_button("Submit Answers")

if submitted:
    st.header("Results & Corrections")
    for i, ((sentence, correct), user_ans) in enumerate(zip(sentences, user_answers), start=1):
        user_ans_clean = user_ans.strip().lower()
        correct_clean = correct.lower()

        if user_ans_clean == correct_clean:
            result = "✅ Correct"
            score += 1
        else:
            result = f"❌ Incorrect — Correct pronoun: **{correct}**"

        st.write(f"**{i}.** {sentence}")
        st.write(f"Your answer: *{user_ans}* — {result}")
        st.write("---")

    st.subheader(f"Final Score: **{score} / 12**")
    if score == 12:
        st.success("Excellent! Your pronoun usage is graduate-level accurate.")
    elif score >= 9:
        st.info("Good work! A few refinements needed.")
    else:
        st.error("You need more practice with academic pronoun consistency.")
