import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(
    path="../vectorstore"
)

collection = client.get_collection(
    "openshift_books"
)

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

question = input("Question: ")

query_embedding = model.encode(
    question
).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5
)

for i, doc in enumerate(results["documents"][0]):

    meta = results["metadatas"][0][i]

    print("\n" + "=" * 80)

    print(
        f"Book: {meta['book']} "
        f"Page: {meta['page']}"
    )

    print("=" * 80)

    print(doc[:1000])