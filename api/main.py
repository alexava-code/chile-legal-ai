from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI(title="Chile Legal Retrieval Prototype")
DOCS = ["Ejemplo ficticio sobre jornada laboral", "Ejemplo ficticio sobre vacaciones", "Ejemplo ficticio sobre contrato de trabajo"]
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(DOCS)

class Query(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    k: int = Field(default=3, ge=1, le=3)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/search")
def search(query: Query):
    scores = cosine_similarity(vectorizer.transform([query.question]), matrix)[0]
    return {"matches": [{"text": DOCS[i], "score": float(scores[i])} for i in scores.argsort()[::-1][:query.k] if scores[i] > 0], "demo_only": True, "notice": "Fictional corpus; not legal advice."}


from api.pjud import router as pjud_router
app.include_router(pjud_router)
