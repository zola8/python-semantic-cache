import logging

from redisvl.extensions.cache.llm import SemanticCache
from redisvl.utils.vectorize import OllamaTextVectorizer

from app.commons import configure_logging
from app.llm import create_response

configure_logging()

logger = logging.getLogger(__name__)

questions = [
    "What is dynamic programming?",
    "What is dynamic programming?",
    "Tell me what dynamic programming is",
]

cache = SemanticCache(
    name="redis-cache",
    redis_url="redis://localhost:6379",
    distance_threshold=0.1,
    ttl=60,
    vectorizer=OllamaTextVectorizer(model='qwen3-embedding:4b')
)

if __name__ == '__main__':
    for question in questions:
        logger.info('-' * 20)
        response = cache.check(prompt=question)

        if response:
            print(f"[HIT] {question}\n\t- {response[0]['response']}")
        else:
            response = create_response(query_question=question)
            cache.store(prompt=question, response=response)
            print(f"[MISS] {question}\n\t- {response}")
