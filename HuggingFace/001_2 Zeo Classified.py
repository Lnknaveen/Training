from transformers import pipeline

import torch

classifier = pipeline(
    "zero-shot-classification",
        model="facebook/bart-large-mnli",
        revision="d7645e1",
        device=0 if torch.cuda.is_available() else -1
    )

result = classifier(
    "I want to trade stocks.",
    candidate_labels=["education", "politics", "business"],
)
print(result)
