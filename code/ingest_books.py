import fitz
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

BOOK_ROOT = "../books"
DB_DIR = "../vectorstore"

CHUNK_SIZE = 1000
OVERLAP = 200
MIN_PAGE_CHARS = 100
EMBED_BATCH_SIZE = 64

client = chromadb.PersistentClient(path=DB_DIR)

try:
    client.delete_collection("openshift_books")
except Exception:
    pass

collection = client.create_collection("openshift_books")

model = SentenceTransformer("BAAI/bge-small-en-v1.5")


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])

        start += (chunk_size - overlap)

    return chunks


def add_batch(chunks, metadatas, start_id):
    """Embed a batch of chunks at once and add them to the collection."""
    embeddings = model.encode(
        chunks,
        batch_size=EMBED_BATCH_SIZE,
        show_progress_bar=False,
    ).tolist()

    ids = [str(start_id + i) for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
    )


pdf_paths = sorted(Path(BOOK_ROOT).rglob("*.pdf"))
print(f"Found {len(pdf_paths)} PDF(s) under {BOOK_ROOT}\n")

doc_id = 0
total_pages = 0

for book_num, pdf_path in enumerate(pdf_paths, start=1):

    filename = pdf_path.name
    folder = pdf_path.parent.name

    try:
        pdf = fitz.open(pdf_path)
    except Exception as exc:
        print(f"[{book_num}/{len(pdf_paths)}] SKIP {filename}: {exc}")
        continue

    book_chunks = []
    book_metadatas = []
    book_pages = 0

    for page_num in range(len(pdf)):

        text = pdf[page_num].get_text()

        if len(text.strip()) < MIN_PAGE_CHARS:
            continue

        book_pages += 1

        for chunk in chunk_text(text):
            book_chunks.append(chunk)
            book_metadatas.append({
                "book": filename,
                "folder": folder,
                "page": page_num + 1,
            })

    pdf.close()

    # Add the whole book in embedding batches.
    for batch_start in range(0, len(book_chunks), EMBED_BATCH_SIZE):
        batch_chunks = book_chunks[batch_start:batch_start + EMBED_BATCH_SIZE]
        batch_metas = book_metadatas[batch_start:batch_start + EMBED_BATCH_SIZE]
        add_batch(batch_chunks, batch_metas, doc_id)
        doc_id += len(batch_chunks)

    total_pages += book_pages

    print(
        f"[{book_num}/{len(pdf_paths)}] {folder}/{filename} -> "
        f"{book_pages} pages, {len(book_chunks)} chunks"
    )

print(
    f"\nDone. Indexed {doc_id} chunks from {total_pages} pages "
    f"across {len(pdf_paths)} book(s)."
)