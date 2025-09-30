import streamlit as st
import requests
import os

API_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("📊 DataInsight AI (Login + Billing)")

if "token" not in st.session_state:
    st.session_state.token = None

if not st.session_state.token:
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        res = requests.post(f"{API_URL}/login", json={"email": email, "password": password})
        if res.status_code == 200:
            st.session_state.token = res.json()["token"]
            st.success("Login successful!")
        else:
            st.error("Login failed")
    st.stop()

st.success("Logged in ✅")
st.write("Now you can upload files & ask AI questions — only if you have an active subscription!")
