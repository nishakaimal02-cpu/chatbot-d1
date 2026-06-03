import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

with st.sidebar:
    st.title("Settings")
    
    system_prompt = st.text_area(
        "System prompt",
        value="You are a helpful assistant who answers questions clearly and concisely.",
        height=150
    )
    
    model = st.selectbox(
        "Model",
        ["gpt-4o-mini", "gpt-4o"]
    )
    
    if st.button("Clear conversation"):
        st.session_state.conversation_history = []
        st.session_state.conversation_history.append({"role": "system", "content": system_prompt})
        st.rerun()

st.title("My AI Chatbot")
st.caption("Build with OpenAI & Streamlit")

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []
    st.session_state.conversation_history.append({"role": "system", "content": system_prompt})

for message in st.session_state.conversation_history:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])        
            
user_input = st.chat_input("Ask me anything...")
if user_input:
    
    with st.chat_message("user"):
        st.write(user_input)
        
    st.session_state.conversation_history.append({"role": "user", "content": user_input})
    
    with st.spinner("Thinking..."):
        response = client.chat.completions.create(
            model=model,
            messages=st.session_state.conversation_history,
            max_tokens=1000,
        )
        reply = response.choices[0].message.content
        Tokens_used = response.usage.total_tokens

    with st.chat_message("assistant"):
        st.write(reply)
        #st.write(Tokens_used)
    
    st.session_state.conversation_history.append({"role": "assistant", "content": reply})