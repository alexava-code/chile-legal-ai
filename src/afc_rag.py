"""Local, evidence-only retrieval baseline; no external API required."""
import json
from pathlib import Path
import pymupdf
from sklearn.feature_extraction.text import TfidfVectorizer

def load_corpus(directory):
    root = Path(directory)
    docs = []
    for meta in sorted(root.glob("*.json")):
        m = json.loads(meta.read_text(encoding="utf-8"))
        if not m.get("source_url") or not m.get("rol"):
            raise ValueError("Missing provenance")
        with pymupdf.open(meta.with_suffix(".pdf")) as pdf:
            for i, page in enumerate(pdf):
                t = page.get_text().strip()
                if t:
                    docs.append(dict(source_id=f"{meta.stem}:{i+1}", rol=m["rol"], tribunal=m["tribunal"], source_url=m["source_url"], page=i+1, text=t))
    return docs

def search(question, docs, k=5):
    if not docs:
        return []
    v = TfidfVectorizer(ngram_range=(1,2))
    matrix = v.fit_transform([d["text"] for d in docs])
    scores = (matrix @ v.transform([question]).T).toarray().ravel()
    return [dict(docs[i], score=float(scores[i])) for i in scores.argsort()[::-1][:k] if scores[i]>0]

def validate_quote(source_id, quote, retrieved):
    q = " ".join(quote.split())
    return bool(q) and any(d["source_id"] == source_id and q in " ".join(d["text"].split()) for d in retrieved)
