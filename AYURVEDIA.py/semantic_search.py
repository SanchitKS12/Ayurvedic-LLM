import json
from sentence_transformers import SentenceTransformer
import chromadb

def main():
   
    model = SentenceTransformer("all-MiniLM-L6-v2")

   
    with open("output_chunks.jsonl", "r", encoding="utf-8") as f:
        chunks = [json.loads(line) for line in f]

  
    chroma_client = chromadb.PersistentClient(path="./chroma_store")

    
    try:
        collection = chroma_client.get_collection("ayurveda_remedies")
        print("📁 Collection 'ayurveda_remedies' found.")
    except chromadb.errors.NotFoundError:
        print("📁 Collection 'ayurveda_remedies' not found. Creating a new one.")
        collection = chroma_client.create_collection("ayurveda_remedies")

        
        texts = [chunk["text"] for chunk in chunks]
        metadatas = [chunk["metadata"] for chunk in chunks]
        ids = [f"id{i}" for i in range(len(texts))]
        embeddings = model.encode(texts).tolist()

        #
        collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        print(f" Added {len(texts)} chunks to ChromaDB.")

    # Perform a semantic search

    
    query = input("\n Enter your query: ")
    query_embedding = model.encode(query).tolist()

    results = collection.query(query_embeddings=[query_embedding], n_results=3)

    print("\n Top Results:")
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        print(f"\n Text: {doc}")
        print(f" Metadata: {meta}")

if __name__ == "__main__":
    main()