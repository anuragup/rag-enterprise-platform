from fastapi import FastAPI
from retrieval.retriever import retrieve
from app.generator import generate_answer

app = FastAPI()


@app.get("/ask")
def ask(query: str):
    docs = retrieve(query)

    answer = generate_answer(query, docs)

    return {
        "query": query,
        "answer": answer,
        "context": docs
    }