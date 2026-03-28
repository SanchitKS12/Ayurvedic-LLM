import json

def flatten_ayurveda_remedies(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    chunks = []

    for disease in data['diseases']:
        name = disease['name']
        symptoms = ', '.join(disease.get('symptoms', []))
        causes = ', '.join(disease.get('causes', []))

        chunks.append({
            "text": f"Disease: {name}\nSymptoms: {symptoms}\nCauses: {causes}",
            "metadata": {"type": "Overview", "disease": name}
        })

        for remedy in disease.get('remedies', []):
            r_type = remedy.get('type', 'Unknown')
            description = remedy.get('description', '')

            if description:
                chunk = {
                    "text": f"Remedy for {name} ({r_type}): {description}",
                    "metadata": {
                        "type": r_type,
                        "disease": name
                    }
                }
                chunks.append(chunk)
            else:
                pass

    return chunks


try:
    if __name__ == "__main__":
        chunks = flatten_ayurveda_remedies("AYURVEDA_REMEDIES (2).json")
    
    with open("output_chunks.jsonl", "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk) + "\n")
    print(f"Done. {len(chunks)} chunks created and saved to 'output_chunks.jsonl'")

except FileNotFoundError:
    print("The JSON File not found for chunking")