from transformers import pipeline

import torch

classifier = pipeline(
	"sentiment-analysis",
	model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
	revision="714eb0f",
	device=0 if torch.cuda.is_available() else -1
)

result = classifier(
    "I've been waiting for a HuggingFace course my whole life."
)
print(result)

result = classifier(
    ["I've been waiting for a HuggingFace course my whole life.", "I hate this so much!"]
)
print(result)



