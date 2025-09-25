How do Transformers work?
-------------------------
- Transformers are language models : they have been trained on large amounts of raw text in a self-supervised fashion
- Self-supervised learning : automatically computed from the inputs of the model. That means that humans are not needed to label the data!
-  Develops a statistical understanding of the language it has been trained on. but it’s less useful for specific practical tasks.
    -  the general pretrained model then goes through a process called transfer learning or fine-tuning. 
        -  the model is fine-tuned in a supervised way — that is, using human-annotated labels — on a given task.


Transfer Learning
-------------------------
- Pretraining is the act of training a model from scratch. the weights are randomly initialized, and the training starts without any prior knowledge.
  - Base Model
    - Very large corpus
    - Days of training
    - $$$ in compute
      - Pretrained language model
- Fine-tuning on the other hand, is the training done after a model has been pretrained.
  - first acquire a pretrained language model, then perform additional training with a dataset specific to your task.
    - why not simply train the model for your final use case from the start (scratch)?
      - Was already trained on a dataset that has some similarities with the fine-tuning dataset.
      - The fine-tuning requires way less data to get decent results.
      - For the same reason, the amount of time and resources needed to get good results are much lower.
    -  One could leverage a pretrained model trained on the English language and then fine-tune it on an arXiv corpus.
       -  Resulting in a science/research-based model.
       -  The knowledge the pretrained model has acquired is “transferred,” hence the term transfer learning.
- Pretrained language model
  - Training can be done on single GPU
  - Easily reproducible
  - $$$ in compute
    - Fine tuned language model

General Transformer architecture
-------------------------
- Encoder (left):
  - The encoder receives an input and builds a representation of it (its features). This means that the model is optimized to acquire understanding from the input.
  - The encoder "encodes" text into numerical representations
    - numerical representations can also be called embeddings or features
  - Components
    - Can have Bi-directional
    - Can have Self attention
- Decoder (right):
  - The decoder uses the encoder’s representation (features) along with other inputs to generate a target sequence. This means that the model is optimized for generating outputs.
  - The decoder "decodes" the representations from the encoder
  - Components
    - Uni-directional
    - Auto-regressive
    - Masked self-attention
- Encoder-decoders
  - The combination of the two parts is known as an encoder-decoder, or sequence-to-sequence transformer 

Each of these parts can be used independently, depending on the task:
- Encoder-only models: Good for tasks that require understanding of the input, such as sentence classification and named entity recognition.
- Decoder-only models: Good for generative tasks such as text generation.
- Encoder-decoder models or sequence-to-sequence models: Good for generative tasks that require an input, such as translation or summarization.

Attention layers
- A key feature of Transformer models is that they are built with special layers called attention layers. 
- “Attention Is All You Need”!
- This layer will tell the model to pay specific attention to certain words in the sentence you passed it (and more or less ignore the others) when dealing with the representation of each word.


The original architecture
- First attention layer in a decoder block pays attention to all (past) inputs to the decoder, but the second attention layer uses the output of the encoder
- The attention mask can also be used in the encoder/decoder to prevent the model from paying attention to some special words

Architectures vs. checkpoints
- Architecture: This is the skeleton of the model — the definition of each layer and each operation that happens within the model.
- Checkpoints: These are the weights that will be loaded in a given architecture.
- Model: This is an umbrella term that isn’t as precise as “architecture” or “checkpoint”: it can mean both. This course will specify architecture or checkpoint when it matters to reduce ambiguity.