"""Toy lexical retrieval baseline; sample text is fictional, not Chilean law."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def retrieve(query, documents, k=3):
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(documents)
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    return [(int(i), float(scores[i]), documents[i])
            for i in scores.argsort()[::-1][:k] if scores[i] > 0]

if __name__ == "__main__":
    docs = ["Ejemplo ficticio sobre jornada laboral",
            "Ejemplo ficticio sobre vacaciones",
            "Ejemplo ficticio sobre contrato de trabajo"]
    print(retrieve("jornada laboral", docs))
