import streamlit as st
from components.sidebar import sidebar_custom

st.set_page_config('Chat-bot', layout='wide', page_icon='🤖')

def main():
    st.title('Chat-bot Streamlit Ollama', text_alignment='center')
    sidebar_custom()

if __name__ == "__main__":
    main()