from transformers import pipeline

import torch


generator = pipeline(
    "text-generation", 
    device=0 if torch.cuda.is_available() else -1
)
result = generator("In this course, we will teach you how to")
print(result)

generator = pipeline(
    "text-generation", 
    model="HuggingFaceTB/SmolLM2-360M"
)
result = generator(
    "In this course, we will teach you how to",
    max_new_tokens=30,
    num_return_sequences=2,
    truncation=True
)
print(result)
