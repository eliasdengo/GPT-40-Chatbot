import os
import json
import streamlit as st
import openai
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()
# Set OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

# configure streamlit page setting 
st.set_page_config(
                   page_icon="💬", 
                   layout="centered",
                   initial_sidebar_state="auto")

# Initialize chat history if not already present in streamlit session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# STREAMLIT page title
st.title(" 🤖 GPT-4 ChatBot")
# display chat history
for chat in st.session_state.chat_history:
    if chat["role"] == "user":
        st.markdown(f"**You:** {chat['content']}")
    else:
        st.markdown(f"**GPT-4:** {chat['content']}")
# user input form
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message here...")
    submit_button = st.form_submit_button(label="Send")
if submit_button and user_input:
    # Append user message to chat history
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    # Generate response from GPT-4
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=st.session_state.chat_history,
        max_tokens=150,
        n=1,
        stop=None,
        temperature=0.7,
    )
    # Extract GPT-4 response
    gpt_response = response.choices[0].message["content"].strip()
    # Append GPT-4 response to chat history
    st.session_state.chat_history.append({"role": "assistant", "content": gpt_response})
    # Display GPT-4 response
    st.markdown(f"**GPT-4:** {gpt_response}")
    
