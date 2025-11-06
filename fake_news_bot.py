import pandas as pd
from fuzzywuzzy import fuzz

def check_fake_news(text):
    try:
        claims_df = pd.read_csv('claims_directory.csv')
    except FileNotFoundError:
        print("Error: claims_directory.csv not found. Please create the file.")
        return False, None, None, None

    for index, row in claims_df.iterrows():
        claim = row['claim']
        is_fake_claim = row['is_fake']
        source = row['source'] # Get the source from the CSV
        similarity = fuzz.ratio(text.lower(), claim.lower())
        if similarity > 70:  # Threshold for considering it a match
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

def main():
    # CLI bot logic
    print("Welcome to the Fake News Directory Bot!")
    while True:
        user_input = input("Enter a news headline or article to check (or 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break
        
        response = process_news_query(user_input)
        print(f"\n{response}")


if __name__ == "__main__":
    # CLI bot execution
    main()