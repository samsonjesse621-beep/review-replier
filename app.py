import streamlit as st
import requests
st.title("Review Replier")
business = st.text_input("Business name")
review = st.text_area("Paste the customer review")
url = "https://integrate.api.nvidia.com/v1/chat/completions"
prompt = lambda: f"Write a short, polite, natural reply from {business} to this customer review. Do not promise refunds or invent facts. Review: {review}"
ask = lambda: requests.post(url, headers={"Authorization": "Bearer " + st.secrets["NVIDIA_API_KEY"]}, json={"model": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning", "messages": [{"role": "user", "content": prompt()}], "max_tokens": 2000}, timeout=180)
clicked = st.button("Write reply")
r = ask() if clicked and review else None
_ = st.write(r.json()["choices"][0]["message"]["content"] if r.ok else f"Error {r.status_code}") if r is not None else None
