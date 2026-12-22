import json
from pathlib import Path

import chromadb
import ollama

BASE_DIR = Path(__file__).parent
CHUNKS_FILE = BASE_DIR / "data" / "chunks.json"
DB_DIR = BASE_DIR / "data" / "chroma_db_050"

MODEL = "bge-m3:latest"
BATCH_SIZE = 16

with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print(f"Завантажено фрагментів: {len(chunks)}")

# Створюємо локальну базу ChromaDB
client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_or_create_collection(
    name="owasp_cheatsheets",
    metadata={"hnsw:space": "cosine"}
)

# Захист від випадкового повторного додавання
if collection.count() > 0:
    print("База вже містить записи:", collection.count())
    print("Індексацію зупинено, щоб не створювати дублікати.")
    raise SystemExit

# Обробляємо фрагменти пакетами
for start in range(0, len(chunks), BATCH_SIZE):
    batch = chunks[start:start + BATCH_SIZE]

    texts = [item["text"] for item in batch]

    # Отримуємо embeddings через Ollama
    response = ollama.embed(
        model=MODEL,
        input=texts
    )

    # Зберігаємо тексти, вектори та метадані
    collection.add(
        ids=[item["id"] for item in batch],
        documents=texts,
        embeddings=response.embeddings,
        metadatas=[item["metadata"] for item in batch]
    )

    print(f"Оброблено: {min(start + BATCH_SIZE, len(chunks))}/{len(chunks)}")

print("\nІндексацію завершено!")
print("Кількість записів у базі:", collection.count())
