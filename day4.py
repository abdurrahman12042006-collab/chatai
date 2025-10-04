import streamlit as st
from google import genai
bot = genai.Client(api_key="AIzaSyC9tw6e4yvrUurU0_NZMwUEk3HvjXtM9Fk")

st.title("My own GPT")
question = st.text_input("Ask anything")

if st.button("send"):
    response = bot.models.generate_content(
        model = "gemini-2.5-flash",
        contents= question
        )
    st.write(question)
