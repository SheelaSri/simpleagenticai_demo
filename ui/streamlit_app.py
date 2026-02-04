import streamlit as st
import requests

st.title("Agentic AI Demo")

goal = st.text_input("Enter research goal")

if st.button("Run Agent"):
    res = response = requests.post(
    "http://api:8000/run",
    params={"goal": goal},
    timeout=30
)
    data = res.json()

    st.subheader("Result")
    st.write(data["result"])

    st.subheader("Steps")
    for s in data["steps"]:
        st.write(s)

    st.subheader("Metrics")
    st.json(data["metrics"])
