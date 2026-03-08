from openai import OpenAI
from dotenv import load_dotenv
import os
import numpy as np

load_dotenv()
client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))


def get_embedding(text):
    response = client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def find_relevant_chunks(question, chunks, top_n=3):
    question_embedding = get_embedding(question)
    scored = []

    for chunk in chunks:
        chunk_embedding = get_embedding(chunk)
        score = cosine_similarity(question_embedding, chunk_embedding)
        scored.append((score, chunk))

    scored.sort(reverse=True)
    return [chunk for score, chunk in scored[:top_n]]
