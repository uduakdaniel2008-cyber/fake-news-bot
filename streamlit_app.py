import streamlit as st
import pandas as pd
from fuzzywuzzy import fuzz

def check_fake_news(text):
    try:
        claims_df = pd.read_csv('claims_directory.csv')
    except FileNotFoundError:
        st.error("Error: claims_directory.csv not found. Please ensure it's in the same directory as the app.")
        return False, None, None, None

    for index, row in claims_df.iterrows():
        claim = row['claim']
        is_fake_claim = row['is_fake']
        source = row['source']
        similarity = fuzz.ratio(text.lower(), claim.lower())
        if similarity > 70:
            return True, claim, is_fake_claim, source
    return False, None, None, None

def process_news_query(user_input):
    is_match, matched_claim, is_fake_claim, matched_source = check_fake_news(user_input)

    response_messages = []

    if is_match:
        if is_fake_claim:
            response_messages.append(f"WARNING: This might be fake news! It's similar to: \"{matched_claim}\"")
        else:
            response_messages.append(f"This claim is similar to a known TRUE claim: \"{matched_claim}\"")
        
        if matched_source:
            if matched_source in ["reuters.com", "apnews.com", "bbc.com/news", "nytimes.com", "washingtonpost.com", "wsj.com", "theguardian.com", "npr.org"]:
                response_messages.append(f"This article appears to be from a RELIABLE source: {matched_source}")
            else:
                response_messages.append(f"This article appears to be from an UNRELIABLE source: {matched_source}")
    else:
        response_messages.append("No direct match found in our database.")

    return "\n".join(response_messages)

st.title("Fake News Detector")

news_input = st.text_area("Enter news headline or article:", height=150)

if st.button("Check News"):
    if news_input:
        result = process_news_query(news_input)
        st.write(result)
    else:
        st.write("Please enter some news to check.")