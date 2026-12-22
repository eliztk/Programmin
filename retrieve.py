import chromadb
import ollama
from pathlib import Path

BASE_DIR = Path(__file__).parent
DB_DIR = BASE_DIR / "data" / "chroma_db_050"

MODEL = "bge-m3:latest"
TOP_K = 6

client = chromadb.PersistentClient(path=str(DB_DIR))
collection = client.get_collection(name="owasp_cheatsheets")


def retrieve(question):
    response = ollama.embed(
        model=MODEL,
        input=[question]
    )

    results = collection.query(
        query_embeddings=response.embeddings,
        n_results=TOP_K,
        include=["documents", "metadatas", "distances"]
    )

    for i, (doc, metadata, distance) in enumerate(
        zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ),
        start=1
    ):
        print(f"\n--- Фрагмент {i} ---")
        print("Документ:", metadata.get("title", ""))
        print("Розділ:", metadata.get("section", ""))
        print(f"Відстань: {distance:.4f}")
        print("Текст:", doc[:700])
        print("Джерело:", metadata.get("url", ""))

    return results


if __name__ == "__main__":
    question = input("Введіть запит: ")
    retrieve(question)
