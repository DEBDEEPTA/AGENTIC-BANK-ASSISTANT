import json
from pathlib import Path

import chromadb

from app.rag.embedding_service import EmbeddingService

JSON_DIR = Path("app/data/generated_json")

client = chromadb.PersistentClient(path="./chroma_db")


def load_all_collections():

    for json_file in JSON_DIR.glob("*.json"):
        collection_name = (json_file.stem)
        print(f"Loading "f"{collection_name}")

        collection = (client.get_or_create_collection(name=collection_name))

        with open(json_file,"r",encoding="utf-8") as f:
            records = json.load(f)
        existing_ids = set()

        try:
            existing = collection.get()
            existing_ids = set(existing["ids"])

        except Exception:
            pass

        for row in records:

            if row["id"] in existing_ids:
                continue

            document = json.dumps(row,ensure_ascii=False)

            collection.upsert(ids=[row["id"]],
                           documents=[document],
                           embeddings=[EmbeddingService.generate_embedding(document)]
                           )

    print("All Collections Loaded")