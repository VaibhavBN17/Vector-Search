from app.database import conn

def insert_document(content, embedding):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO documents (content, embedding)
            VALUES (%s, %s::vector)
            """,
            (content, embedding)
        )
    conn.commit()

def search_similar(query_embedding, limit=10):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT content,
                   embedding <-> %s::vector AS distance
            FROM documents
            ORDER BY distance
            LIMIT %s;
            """,
            (query_embedding, limit)
        )
        return cur.fetchall()

def insert_url_document(content, url, embedding):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO url_documents (content, url, embedding)
            VALUES (%s, %s, %s::vector)
            """,
            (content, url, embedding)
        )
    conn.commit()

def search_url_documents(query_embedding, limit=10):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT content,
                   url,
                   embedding <-> %s::vector AS distance
            FROM url_documents
            ORDER BY distance
            LIMIT %s;
            """,
            (query_embedding, limit)
        )
        return cur.fetchall()

#embedding <=> %s::vector AS distance
# def search_similar(query_embedding, limit=3):
#     with conn.cursor() as cur:
#         cur.execute(
#             """
#             SELECT content,
#                    embedding <=> %s::vector AS distance
#             FROM documents
#             ORDER BY distance
#             LIMIT %s;
#             """,
#             (query_embedding, limit)
#         )
#         return cur.fetchall()


    #         SELECT content, embedding <=> %s::vector AS distance
    #         FROM documents
    #         WHERE embedding <=> %s::vector < 0.8
    #         ORDER BY distance
    #         LIMIT %s
    #         """,
    #         (query_embedding, query_embedding, limit)
    #     )
    #     results = cur.fetchall()   # ✅ fetch while cursor is open

    
