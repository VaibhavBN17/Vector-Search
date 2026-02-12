from fastapi import FastAPI
from app.embedding import generate_embedding
from app.models import (
    insert_document,
    search_similar,
    search_url_documents,
    insert_url_document
)
from app.schemas import TextInput, UrlDocumentInput

app = FastAPI()


@app.get("/debug")
def debug():
    from app.database import conn
    with conn.cursor() as cur:
        cur.execute("SELECT count(*) FROM documents;")
        return {"count": cur.fetchone()[0]}


@app.post("/add")
def add_document(data: TextInput):
    embedding = generate_embedding(data.text)
    insert_document(data.text, embedding)
    return {"status": "stored"}


@app.post("/search")
def search(data: TextInput):
    query_embedding = generate_embedding(data.text)
    results = search_similar(query_embedding, limit=10)

    return [
        {"content": row[0], "distance": float(row[1])}
        for row in results
    ]


@app.post("/add-url")
def add_url_document(data: UrlDocumentInput):
    embedding = generate_embedding(data.content)
    insert_url_document(data.content, data.url, embedding)
    return {"status": "stored"}


@app.post("/search-url")
def search_url(data: TextInput):
    query_embedding = generate_embedding(data.text)
    rows = search_url_documents(query_embedding, limit=10)

    return [
        {
            "content": row[0],
            "url": row[1],
            "distance": float(row[2])
        }
        for row in rows
    ]


# @app.post("/search")
# def search(data: TextInput):
#     query_embedding = generate_embedding(data.text)
#     results = search_similar(query_embedding)

#     return [
#         {"content": row[0], "distance": row[1]}
#         for row in results
#     ]
