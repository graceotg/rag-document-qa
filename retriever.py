# --------------- STAGE 3: FINDING RELEVANT CHUNKS --------------- #
import re

# Useless words
STOP_WORDS = {"what", "are", "the", "of", "a", "an", "is", "in", "on", "at", "to", "and", "or", "for", "name", "names"}


def find_relevant_chunks(question, chunks, top_n=3):
    question_words = set(re.sub(r'[^\w\s]', '', question.lower()).split()) - STOP_WORDS
    scored = []

    for chunk in chunks:
        chunk_words = set(re.sub(r'[^\w\s]', '', chunk.lower()).split())
        score = len(question_words & chunk_words)
        scored.append((score, chunk))

    scored.sort(reverse=True)
    return [chunk for score, chunk in scored[:top_n]]
