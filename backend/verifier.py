import re
import requests
import wikipedia
from nltk.tokenize import sent_tokenize

def extract_sentences(text):
    return sent_tokenize(text)

def extract_citations(text):
    urls = re.findall(r'https?://\S+', text)
    citations = re.findall(r'\([A-Za-z]+ et al\., \d{4}\)', text)
    return urls, citations

def verify_url(url):
    try:
        r = requests.get(url, timeout=5)
        return r.status_code == 200
    except:
        return False

def verify_claim(claim):
    try:
        results = wikipedia.search(claim)
        return len(results) > 0
    except:
        return False

def calculate_trust_score(results):
    verified = sum(1 for r in results if r["status"] == "Verified")
    return int((verified / len(results)) * 100) if results else 0
