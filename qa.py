# --------------- STAGE 4: TALKING TO OPENAI --------------- #

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_question(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)

    messages = [
        {"role": "system", "content": "Answer questions using only the context provided. If the answer isn't in the context, say so."},
        {"role": "user", "content": f"Context: \n{context}\n\nQuestion: {question}"}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content