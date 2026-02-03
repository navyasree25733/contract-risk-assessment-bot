import re

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9.,() ]', '', text)
    return text.strip()

def split_clauses(text):
    return text.split(".")
