import streamlit as st
from groq import Groq

st.title('Code Generator')

client = Groq(api_key=st.secrets["GROQ_API_KEY"])
MODEL = "llama-3.1-8b-instant"

user_input = st.text_area("Enter Problem Statement")
option = st.selectbox('Select Programming Language', ('Python', 'C', 'C++'))

if st.button('Generate'):
    prompt = f"""
    You are an expert coder, who is good at coding a given problem statement into target programming language.
    Help me code the problem statement into: {option}

    {user_input}

    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}])
    result = response.choices[0].message.content
    st.success("{}".format(result))

