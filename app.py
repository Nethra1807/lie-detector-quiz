import streamlit as st
from questions import questions
from results import get_verdict

st.markdown(
    "<h1 style='text-align: center;'>Lie Detector Quiz!</h1>",
    unsafe_allow_html=True
)
st.write("Answer honestly… we’re analyzing your truth patterns ")


score = 0

answers = []

for q in questions:
    answer = st.radio(
        q["question"],
        ["Yes", "No"],
        index=None,
        key=q["question"]
    )
    
    answers.append(answer)
    
    if answer == "Yes":
        score += q["suspicion"]



if st.button("Analyze Truth"):
    with st.spinner("Analyzing truth patterns..."):
        import time
        time.sleep(2)
    if "Select an option" in answers:
        st.warning("Please answer all questions first!")
    
    else:
        verdict = get_verdict(score)
        if score < 30:
            st.success(verdict)
        elif score < 70:
            st.warning(verdict)
        else:
            st.error(verdict)

        st.subheader("Results:")
        st.write("Suspicion Score:", score)
        st.write("Verdict:", verdict)

    
