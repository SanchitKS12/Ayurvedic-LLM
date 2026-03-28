import json
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')  # 'NV-Embed-v2'

obj = []
with open('output_chunks.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        obj.append(json.loads(line))

texts = [item["text"] for item in obj]
a = model.encode(texts, convert_to_tensor=True)

# cosSimilarity = util.cos_sim(a, a)

# all_combinations = []
# for i in range(len(cosSimilarity) - 1):
#     for j in range(i + 1, len(cosSimilarity)):
#         all_combinations.append((float(cosSimilarity[i][j]), i, j))

# top_similar = sorted(all_combinations, key=lambda x: x[0], reverse=True)
# print("\n Top 5 most semantically similar pairs:")
# for score, i, j in top_similar[:5]:
#     print(f"\n Similarity: {score:.4f}")
#     print(f" Chunk {i}: {texts[i]}")
#     print(f" Chunk {j}: {texts[j]}")
      

# SEMANTIC SEARCH 
def semantic_search(query, top_k=3):
    query_embedding = model.encode(query, convert_to_tensor=True)
    results = util.cos_sim(query_embedding, a)[0]  

    top_results = sorted(enumerate(results), key=lambda x: x[1], reverse=True)[:top_k]
    
    for idx in top_results:
        print(f" Text: {texts[idx]}")


user_query = input("Please enter your query :")
results = semantic_search(user_query, top_k=3)

with open('LLM_INPUT.jsonl', 'w', encoding='utf-8') as f:
    for item in results:
        f.write(json.dumps(item) + '\n')
