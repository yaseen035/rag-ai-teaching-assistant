from sentence_transformers import SentenceTransformer
import pandas as pd
import json
import os

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")  # Load the pre-trained model
embeddings_dict = []
json_files = sorted(os.listdir("cleaned_merged_chunks"))

for json_file in json_files:
    with open(f"cleaned_merged_chunks/{json_file}") as f:
        file = json.load(f)

    print(f"Creating Embeddings for {json_file}")
    
    embeddings = model.encode([e['text'] for e in file])
    
    for i, chunk in enumerate(file):
        chunk["embedding"] = embeddings[i].tolist()

        embeddings_dict.append(chunk)

df = pd.DataFrame.from_records(embeddings_dict)
df.to_parquet("processed_embeddings.parquet")