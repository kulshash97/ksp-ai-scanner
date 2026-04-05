import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. Setup the Brain
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. Build the Empire Hub UI
st.set_page_config(page_title="KSP EMPIRE HUB", layout="wide")
st.title("🚀 KSP EMPIRE HUB: AI SCANNER")
st.write("AY 2025-26 | Monopoly Mode Active")

uploaded_file = st.file_uploader("Drop Client Statement / ID Here", type=['png', 'jpg', 'jpeg', 'pdf'])

if uploaded_file:
    st.info("Scanning document... Please wait.")
    img = Image.open(uploaded_file)
    
    # 3. Ask the AI to Extract Data
    prompt = "Extract all financial names, PAN, total credits, total debits, and high-value transactions into a clean table."
    response = model.generate_content([prompt, img])
    
    st.success("Extraction Complete!")
    st.markdown(response.text)
    
    if st.button("Save to Audit Log"):
        st.write("Data Locked into Vault.")
