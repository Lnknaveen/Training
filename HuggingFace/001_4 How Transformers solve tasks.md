It’s helpful to understand that most tasks follow a similar pattern
- Input data is processed through a model
- The output is interpreted for a specific task
- The differences lie in 
  - How the data is prepared, 
  - What model architecture variant is used, 
  - and how the output is processed.

Transformer models for language
- Language models are at the heart of modern NLP.
- They’re designed to understand and generate human language by learning the statistical patterns and relationships between words or tokens in text.

How language models work
- Language models work by being trained to predict the probability of a word given the context of surrounding words.
- Masked language modeling (MLM)
  - Used by encoder models like BERT, this approach randomly masks some tokens in the input and trains the model to predict the original tokens based on the surrounding context. This allows the model to learn bidirectional context (looking at words both before and after the masked word).
- Causal language modeling (CLM):
  - Used by decoder models like GPT, this approach predicts the next token based on all previous tokens in the sequence. The model can only use context from the left (previous tokens) to predict the next token.

Types of language models
- Encoder-only models (like BERT): These models use a bidirectional approach to understand context from both directions. 
  - They’re best suited for tasks that require deep understanding of text, such as classification, named entity recognition, and question answering.
- Decoder-only models (like GPT, Llama): These models process text from left to right and are particularly good at text generation tasks. They can complete sentences, write essays, or even generate code based on a prompt.
- Encoder-decoder models (like T5, BART): These models combine both approaches, using an encoder to understand the input and a decoder to generate output. They excel at sequence-to-sequence tasks like translation, summarization, and question answering.

Choosing the right model
- Tasks requiring bidirectional context use encoders
- Tasks generating text use decoders
- Tasks converting one sequence to another use encoder-decoders

Text generation
