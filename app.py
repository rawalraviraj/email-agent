import streamlit as st
from agent import rewrite_email

st.set_page_config(
    page_title="AI Email Professionalizer",
    page_icon="✉️",
    layout="centered"
)

st.title("✉️ AI Email Professionalizer")
st.write("Convert casual emails into professional, polished communication using AI.")

# Input box
user_input = st.text_area(
    "Enter your email:",
    height=200,
    placeholder="Hey team, just wanted to tell you that the demo is kind of ready..."
)

# Button
if st.button("Make it Professional"):
    if user_input.strip() == "":
        st.warning("Please enter an email first.")
    else:
        with st.spinner("Rewriting your email..."):
            professional_email = rewrite_email(user_input)

        # Output box
        st.text_area(
            "Professional Email:",
            professional_email,
            height=250
        )
