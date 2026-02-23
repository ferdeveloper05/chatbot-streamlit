import streamlit as st
from components.sidebar import sidebar_custom, init_session_state
from components.chat_area import chat_container

st.set_page_config(page_title='Chat-bot', layout='wide', page_icon='🤖')

def main():
    init_session_state()
    
    st.markdown("<h1 style='text-align: center;'>Chat-bot Streamlit Ollama</h1>", unsafe_allow_html=True)
    
    sidebar_custom()
    chat_container()

if __name__ == "__main__":
    main()