import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="청주리버파크자이 입주민 통합 관리",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Streamlit 기본 상단 여백 및 메뉴 숨김
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
        }
        iframe {
            border: none;
            width: 100%;
            min-height: 100vh;
        }
    </style>
""", unsafe_allow_html=True)

GAS_URL = "https://script.google.com/macros/s/AKfycbzD1Hx1fszhYSMpkQmipV8mp2HEEH7CveD-9k7TIDORXb3NnfVl1CsT1B_g-xlALNiNmA/exec"

components.iframe(GAS_URL, height=1600, scrolling=True)
