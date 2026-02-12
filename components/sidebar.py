import streamlit as st
from PIL import Image


# 
def sidebar_custom():
    logo = Image.open('assets/logos/deepseek-color1.png')
    st.logo(image=logo, size='large')
    with st.sidebar:
        st.title('sidebar')