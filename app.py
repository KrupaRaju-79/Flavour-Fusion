import streamlit as st
import google.generativeai as genai
import random
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Model configuration
generation_config = {
    "temperature": 0.75,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config
)

# Joke Function
def get_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why do Java developers wear glasses? Because they don’t C#!",
        "Why was the computer cold? It left its Windows open!"
    ]
    return random.choice(jokes)

# Recipe Generation Function
def recipe_generation(user_input, word_count):
    st.write("⏳ Generating your delicious recipe...")
    st.info(get_joke())

    prompt = f"Write a detailed {word_count} word recipe blog about {user_input}"

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# Streamlit UI
st.title("🍲 Flavour Fusion - AI Recipe Blog Generator")

topic = st.text_input("Enter Recipe Topic")
word_count = st.slider("Select Word Count", 300, 2000, 800)

if st.button("Generate Recipe"):
    if topic:
        output = recipe_generation(topic, word_count)
        st.write(output)
    else:
        st.warning("Please enter a topic.")
