import re

def remove_links(text):
    return re.sub(r'http\S+|www\S+', '', str(text))

def remove_html(text):
    return re.sub(r'<.*?>', '', str(text))

def remove_emojis(text):
    return re.sub(r'[^\w\s]', '', str(text))

def normalize_text(text):
    return text.lower()

def remove_short(text):
    return text if len(text.split()) > 3 else None