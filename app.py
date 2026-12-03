import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="My Chatbot", page_icon="🤖")

st.title("🤖 My Product Chatbot")
st.write("Ask me anything about your products!")

df = pd.read_csv("data/product.csv")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask about your products..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    question = prompt.lower()

    if "cotton shirt" in question:
        product = df[df["product_name"].str.lower() == "cotton shirt"]
    elif "leather bag" in question:
        product = df[df["product_name"].str.lower() == "leather bag"]
    elif "wireless head" in question:
        product = df[df["product_name"].str.lower().str.contains("wireless head")]
    elif "pen" in question:
        product = df[df["product_name"].str.lower() == "pen"]
    elif "book" in question:
        product = df[df["product_name"].str.lower() == "book"]
    else:
        product = pd.DataFrame()

    if not product.empty:
        row = product.iloc[0]

        answer = (
            f"Product: {row['product_name']}\n\n"
            f"Category: {row['category']}\n\n"
            f"Price: Rs. {row['price']}\n\n"
            f"Stock: {row['stock']}"
        )
    else:
        answer = "Sorry, I could not find that product. Please try another product name."

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)
        answer = "Sorry, I could not find that product. Please try another product name."

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)