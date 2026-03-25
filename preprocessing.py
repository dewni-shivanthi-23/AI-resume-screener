# preprocessing.py
import re

def clean_text(text):
    """
    Cleans and normalizes resume and job description text for consistency.
    - Converts to lowercase
    - Removes special characters, multiple spaces, and non-ASCII symbols
    - Keeps useful punctuation (commas, dots)
    """
    if not isinstance(text, str):
        return ""
    
    # Lowercase
    text = text.lower()

    # Remove non-ASCII chars (like emojis)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)

    # Remove unwanted characters (except . , and basic punctuations)
    text = re.sub(r'[^a-z0-9.,;:!?() ]', ' ', text)

    # Replace multiple spaces with one
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def extract_keywords(text):
    """
    Extracts keywords (simple tokenizer).
    You can improve this later with spaCy or nltk.
    """
    if not isinstance(text, str):
        return []
    text = clean_text(text)
    words = text.split()
    # remove very short tokens (like 'a', 'an')
    return [w for w in words if len(w) > 2]
