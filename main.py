# -------------- Where application is running -------------- #

from file_reader import read_file
from chunker import splitting_text_into_chunks
from retriever import find_relevant_chunks
from qa import ask_question

text = read_file("documents/Fantastic-Mr-Fox-Dahl-Roald.txt")
chunks = splitting_text_into_chunks(text)

question = "What are the name of the three farmers ?"
relevant = find_relevant_chunks(question, chunks)

answer = ask_question(question, relevant)
print(answer)
