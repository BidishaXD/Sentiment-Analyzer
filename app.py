import streamlit as st
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk
from utils import clean_text, get_sentiment_details

# 1. Page Configuration
st.set_page_config(page_title="Sentiment AI", page_icon="📊", layout="centered")

# 2. Resource Loading
@st.cache_resource
def load_model():
    try:
        nltk.data.find('sentiment/vader_lexicon.zip')
    except LookupError:
        nltk.download('vader_lexicon')
    return SentimentIntensityAnalyzer()

sia = load_model()

# 3. Sidebar Info
with st.sidebar:
    st.title("About")
    st.info("This app uses the VADER model to analyze text sentiment without a database.")

# 4. Main UI
st.title("Text Sentiment Analyzer")
st.write("Enter text below to see if the tone is positive, negative, or neutral.")

user_input = st.text_area("Input Text:", placeholder="Example: I'm so excited to build this Python app!", height=150)

if st.button("Analyze Sentiment", use_container_width=True):
    if user_input.strip():
        # --- PROCESS START ---
        
        # Step 1: Clean using utils
        cleaned_text = clean_text(user_input)
        
        # Step 2: Analyze
        scores = sia.polarity_scores(cleaned_text)
        compound = scores['compound']
        
        # Step 3: Get formatting from utils
        label, emoji, style = get_sentiment_details(compound)
        
        # Step 4: Display Results
        st.divider()
        if style == "success":
            st.success(f"### {label} {emoji}")
            st.balloons()
        elif style == "error":
            st.error(f"### {label} {emoji}")
        else:
            st.info(f"### {label} {emoji}")
            
        # Step 5: Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Positivity", f"{scores['pos']:.2f}")
        col2.metric("Neutrality", f"{scores['neu']:.2f}")
        col3.metric("Negativity", f"{scores['neg']:.2f}")
        
        # Step 6: Download Report
        report = f"TEXT: {user_input}\nRESULT: {label}\nSCORE: {compound}"
        st.download_button("Download Result", data=report, file_name="analysis.txt")
        
    else:
        st.warning("Please enter some text first!")

st.divider()
st.caption("Developed with Python & Streamlit")