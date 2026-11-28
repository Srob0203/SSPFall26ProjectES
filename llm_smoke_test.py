import os
from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="google/gemma-3-1b-it",
    token=os.getenv("HF_TOKEN"),
    device=-1
)

messages = [
    {"role": "user", "content": "Explain what a Python function is in one sentence."}
]

result = pipe(messages, max_new_tokens=30)

print(result)
print("LLM test completed successfully.")