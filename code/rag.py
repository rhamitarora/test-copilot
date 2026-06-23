import chromadb
import ollama

from sentence_transformers import (
    SentenceTransformer
)

client = chromadb.PersistentClient(
    path="../vectorstore"
)

collection = client.get_collection(
    "openshift_books"
)

embed_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

question = input("Question: ")

query_embedding = embed_model.encode(
    question
).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=10
)

context = ""

sources = []

for i, doc in enumerate(
    results["documents"][0]
):

    meta = results["metadatas"][0][i]

    context += f"\n\n{doc}"

    sources.append(
        f"{meta['book']} page {meta['page']}"
    )

prompt = f"""
You are an OpenShift expert.

Answer ONLY from the supplied context.

If the answer is not found in the
context, say:

'I could not find that in the books.'

Context:
{context}

Question:
{question}
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print()
print(response["message"]["content"])