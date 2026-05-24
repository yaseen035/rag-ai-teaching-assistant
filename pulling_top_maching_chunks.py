from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd 
# from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")  # Load the pre-trained model
df = pd.read_parquet("processed_embeddings.parquet")

# Embedding the incoming question
incoming_question = input("Ask any question about Scholarships: ")
question_embedding = model.encode(incoming_question)

# Reshape the embeddings (1D to 2D) for cosine similarity calculation
reshape_question_embedding = question_embedding
embeddings = np.stack(df["embedding"].values).astype(np.float32)

# print(embeddings.shape)                Output : (1215, 384)
# print(reshape_question_embedding.shape) Output : (1, 384)

# df_question = pd.DataFrame(reshape_question_embedding)
# df_question.to_parquet("question.parquet")

similarity = model.similarity(embeddings, reshape_question_embedding).flatten().numpy()
top_results = 5
max_index = similarity.argsort()[::-1][:top_results]
print(max_index)
retrieved_chunks = df.iloc[max_index][['video_no', "video_title", "start", "end", "text"]]

# Create a good prompt for the LLM to answer the question based on the retrieved chunks
prompt = f'''
You are a helpful assistant that answers questions about scholarships.

User Question: {incoming_question}

Instructions:
1. Analyze the retrieved chunks of information below.
2. ONLY include and discuss the chunks that directly answer the user's question. Completely ignore any chunks that contain unrelated or general context.
3. For the relevant chunks only, provide the video number, video title, timestamp, and content in a line-by-line style.
4. If none of the retrieved chunks are relevant to the user's question, respond with "Sorry, I couldn't find any information related to your question."

Here are the retrieved chunks of information:

{retrieved_chunks.to_json(orient='records', indent=4)}
'''

with open("prompt.txt", "w") as f:
    f.write(prompt)

