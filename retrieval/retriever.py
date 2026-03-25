import chromadb

PERSIST_DIR = "vectorstore"
COLLECTION_NAME = "bank_docs"


# -----------------------------
# Persistent client
# -----------------------------
def get_client():
    return chromadb.PersistentClient(path=PERSIST_DIR)


# -----------------------------
# Get collection
# -----------------------------
def get_collection():
    client = get_client()
    return client.get_collection(name=COLLECTION_NAME)


# -----------------------------
# Retrieve
# -----------------------------
def retrieve(query, top_k=3):
    collection = get_collection()

    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )

    documents = results.get("documents", [[]])[0]

    if not documents:
        return ["No relevant documents found"]

    return documents