import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from  joblib import load
import requests
df = load("model.joblib")
def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    embedding = r.json()["embeddings"] 
    return embedding
incoming_query = input("Ask  A question")
question_embedding = create_embedding([incoming_query])[0]
   
# Find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
# print(similarities)
top_results = 3
max_indx = similarities.argsort()[::-1][0:top_results]

new_df = df.loc[max_indx] 


user_input=new_df[["tittle", "text","start","end"]]
prompt = (f" {user_input} give me vlaues full start,end ,tittle, not give me index")


url = "http://localhost:11434/api/generate"


response = requests.post(url, json={
    "model": "llama3.2",
    "prompt": prompt,
    "stream": False
})

data = response.json()['response']
print(data)