# python-semantic-cache

Install dependencies.

```bash
pip install -r requirements.txt
```

Run ollama models.

```shell
ollama pull mistral:7b
ollama pull qwen3-embedding:4b
```

# Screenshots

```python
cached_question = "What is dynamic programming?"

questions = [
    "What is dynamic programming?",
    "Tell me what dynamic programming is",
    "Don't explain dynamic programming",
    "What is linear programming?",
    "What is dynamic typing",
]
```

![output1.jpg](output1.jpg)
