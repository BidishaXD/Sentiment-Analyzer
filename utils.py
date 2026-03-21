import re

def clean_text(text):
    """
    Cleans the input text to help the sentiment analyzer be more accurate.
    """
    if not text:
        return ""
    
    # 1. Convert to lowercase
    text = text.lower()
    
    # 2. Remove URLs/Links (VADER doesn't need them)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # 3. Remove extra whitespace/tabs
    text = " ".join(text.split())
    
    return text

def get_sentiment_details(compound_score):
    """
    Determines the visual style and label based on the score.
    """
    if compound_score >= 0.05:
        return "Positive", "😄", "success"
    elif compound_score <= -0.05:
        return "Negative", "😡", "error"
    else:
        return "Neutral", "😐", "info"