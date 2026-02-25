import streamlit as st
from google import genai
import os
from google.genai import types
from dotenv import load_dotenv

load_dotenv(".env.development")

# --- Setup ---
st.set_page_config(page_title="Brutal Trainer", page_icon="🤘")
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("🚨 GEMINI_API_KEY not found in .env.development")
    st.stop()

client = genai.Client(api_key=API_KEY)

# --- UI ---
st.title("🤘 The Brutal Trainer: Playlist Edition")

col1, col2 = st.columns(2)
with col1:
    sport = st.selectbox("Sport", ["Road Cycling", "MMA/K1", "Heavy Bag Work"])
    intensity = st.slider("Intensity", 1, 11, 9)
with col2:
    bands = st.text_input("Favorite Bands (comma separated)", "Slayer, Gojira, Meshuggah")
    goal = st.text_input("Training Goal", "60 min FTP Test / 5 Rounds Sparring")

if st.button("GENERATE WORKOUT & PLAYLIST"):
    # 1. THE SYSTEM INSTRUCTION (The "DNA")
    # This defines the persona and the formatting rules.
    sys_instruct = f"""
    Create a high-intensity {sport} workout for: {goal}.
    The intensity level is {intensity}/11.
    
    Then, curate a 'Suffer-Fest Playlist' inspired by {bands}.
    Match the songs to the training phases:
    - Warmup: Mid-tempo, building tension.
    - Main Set: High BPM, crushing riffs.
    - The Final Push: The most aggressive, fastest tracks.
    - Cool Down: Atmospheric/Dark ambient metal.
    
    Format the output with aggressive, metal-inspired headings.
    """

    # 2. THE USER PROMPT (The "Mission")
    # This is the specific data for this run.
    user_mission = f"""
    Forge a workout for: {goal}. 
    Musical inspiration: {bands}.
    
    Playlist Requirements:
    - Warmup: Mid-tempo tension.
    - Main Set: High BPM crushing riffs.
    - The Final Push: Extreme speed/aggression.
    - Cool Down: Atmospheric/Dark ambient metal.
    """
    
    with st.spinner("Forging the iron..."):
        response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=goal,
                config=types.GenerateContentConfig(
                    system_instruction=sys_instruct,
                    temperature=0.8
                )
            )
        
        # Display the result
        st.markdown("---")
        st.markdown(response.text)
        
        # Add a "Copy to Clipboard" vibe
        st.button("Copy Playlist to Clipboard", on_click=lambda: st.write("Playlist copied! (Simulated)"))