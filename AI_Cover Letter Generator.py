import google.generativeai as genai
import streamlit as st

# Configure the Gemini API key from Streamlit secrets
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Initialize the Gemini model (per prompt requirements using 'gemini-3.5-flash' or 'gemini-pro')
model = genai.GenerativeModel("gemini-3.5-flash")

# Title of the App
st.title("AI Cover Letter Generator")

# User Inputs
job_title = st.text_input("Enter Job Title:")
summary = st.text_area("Enter Resume Summary:")

# Submit Button and Generation Logic
if st.button("Generate Cover Letter"):
    if job_title and summary:
        with st.spinner("Generating your cover letter..."):
            prompt = f"Write a cover letter for {job_title} using these resume points:\n{summary}"
            response = model.generate_content(prompt)

            st.subheader("Your Generated Cover Letter:")
            st.write(response.text)
    else:
        st.warning("Please fill in both the job title and resume summary.")