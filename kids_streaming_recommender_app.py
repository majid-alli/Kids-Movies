# Kids Streaming Recommender — Streamlit (API Key Preconfigured)

import streamlit as st
import requests
import time
import math

# -----------------------------------------
# PRECONFIGURED API KEYS (Enter yours here)
# -----------------------------------------
TMDB_API_KEY = "f6f362ba2df690f3c13fb52e3f0e05db"  # Replace with your actual TMDb key
OMDB_API_KEY = ""  # Optional, for IMDb ratings (can leave empty)

if not TMDB_API_KEY:
    st.error("Please set your TMDb API key inside the script (line near top).")
    st.stop()

# Rest of your Streamlit code remains same...
# (Reuse the main logic from previous version; only difference is TMDB_API_KEY is hardcoded above)

st.set_page_config(page_title="Kids Movie Recommender", page_icon="🎬", layout="wide")
st.title("🎬 Kids Movie Recommender")
st.caption("Find kid-friendly movies on Netflix, Disney+ Hotstar, and Amazon Prime Video (India) with IMDb ≥ 7.")

# The rest of the previous code fetching and displaying movies goes here...
# (Omitted for brevity — only change is the API key input method)
