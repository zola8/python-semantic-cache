import logging

import numpy as np

from app.commons import configure_logging
from app.llm import create_embeddings

configure_logging()

logger = logging.getLogger(__name__)

cached_question = "What is dynamic programming?"

questions = [
    "What is dynamic programming?",
    "Tell me what dynamic programming is",
    "Don't explain dynamic programming",
    "What is linear programming?",
    "What is dynamic typing",
]

cached_embeddings = []
cached_responses = []

SIMILARITY_THRESHOLD = 0.9

if __name__ == '__main__':
    embeddings = np.array(create_embeddings([cached_question] + questions))
    norms = np.linalg.norm(embeddings, axis=1)
    similarities = (embeddings[1:] @ embeddings[0]) / (norms[1:] * norms[0])
    print(similarities)
    # [0.99982205 0.96344241 0.84468848 0.68002027 0.72533316]

    for threshold in [0.6, 0.7, 0.8, 0.9]:
        print(f"Threshold: {threshold}")

        for question, similarity in zip(questions, similarities):
            status = 'HIT' if similarity > threshold else 'MISS'
            print(f"Status: {status}, similarity: {similarity:.2f} - Question: {question}")
