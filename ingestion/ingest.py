import uuid
import chromadb
import hashlib


# -----------------------------
# Config
# -----------------------------
DATA_PATH = "data/bank_docs.txt"
PERSIST_DIR = "vectorstore"
COLLECTION_NAME = "bank_docs"

CHUNK_SIZE = 300
CHUNK_OVERLAP = 50


# -----------------------------
# Load data
# -----------------------------
def load_documents(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# -----------------------------
# Chunking
# -----------------------------
def chunk_text(text, chunk_size=300, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


# -----------------------------
# Chroma client (PERSISTENT)
# -----------------------------
def get_client():
    return chromadb.PersistentClient(path=PERSIST_DIR)


# -----------------------------
# Ingestion
# -----------------------------
def ingest():
    print("🔹 Loading documents...")
    text = load_documents(DATA_PATH)

    print("🔹 Chunking...")
    chunks = chunk_text(text, CHUNK_SIZE, CHUNK_OVERLAP)
    print(f"🔹 Total chunks: {len(chunks)}")

    client = get_client()

    # Reset collection (idempotent)
    try:
        #client.delete_collection(COLLECTION_NAME)
        print("🔸 Old collection deleted")
    except Exception:
        print("🔸 No existing collection found")

    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    print("🔹 Adding documents to vector DB...")


    def generate_id(text):
        return hashlib.md5(text.encode()).hexdigest()

    ids = [generate_id(chunk) for chunk in chunks]

    collection.add(documents=chunks,ids=ids)

    print("✅ Ingestion complete (persisted on disk)")


# -----------------------------
# Entry
# -----------------------------
if __name__ == "__main__":
    ingest()