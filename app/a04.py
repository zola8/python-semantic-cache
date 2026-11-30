import logging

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
    embeddings = create_embeddings([cached_question] + questions)
    similarities = embeddings[1:] @ embeddings[0]
    print()

#     https://www.youtube.com/watch?v=f5p-Ey9n7tY

