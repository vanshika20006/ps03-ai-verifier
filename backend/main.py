from fastapi import FastAPI
from pydantic import BaseModel
import nltk
from fastapi.middleware.cors import CORSMiddleware

from verifier import (
    extract_sentences,
    extract_citations,
    verify_url,
    verify_claim,
    calculate_trust_score
)

nltk.download("punkt")
nltk.download("punkt_tab")

app = FastAPI(title="AI Hallucination & Citation Verifier")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # hackathon-safe
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str

@app.post("/verify")
def verify_text(input: TextInput):
    text = input.text

    sentences = extract_sentences(text)
    urls, citations = extract_citations(text)

    claim_results = []
    for s in sentences:
        status = "Verified" if verify_claim(s) else "Hallucinated"
        claim_results.append({
            "claim": s,
            "status": status
        })

    url_results = []
    for u in urls:
        url_results.append({
            "url": u,
            "status": "Valid" if verify_url(u) else "Broken / Fake"
        })

    trust_score = calculate_trust_score(claim_results)

    return {
        "claims": claim_results,
        "citations": citations,
        "urls": url_results,
        "trust_score": trust_score
    }
