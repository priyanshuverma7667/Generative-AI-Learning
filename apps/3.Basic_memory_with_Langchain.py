# Using Streamlit creating a GUI based chatboat.

# Streamlit is pythons library that support GUI.


from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite" , 
    timeout=30,
)

st.title(":material/smart_toy: I am Groot -- AI QnA ChatBot")
st.markdown("My QnA chatBot using Langchain & Google Gemini !")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask Anything...")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(st.session_state.messages)
    st.chat_message("ai").markdown(res.text)
    st.session_state.messages.append({"role":"ai","content":res.text})