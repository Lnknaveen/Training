Transformers, what can they do?
--------------------------------
Transformers are pretrained AI models that can understand and process different types of data — like text, images, and audio — to solve a wide range of tasks in natural language processing, computer vision, speech, and beyond.

Pipeline function
--------------------------------
- The pipeline function is a high-level API that simplifies using pretrained Transformer models for NLP tasks on one or more texts.
- Pre-processing -> Model -> Post-Processing
- There are three main steps involved when you pass some text to a pipeline:
  1. The text is preprocessed into a format the model can understand.
  2. The preprocessed inputs are passed to the model.
  3. The predictions of the model are post-processed, so you can make sense of them.
- The pipeline() function supports multiple modalities, allowing you to work with text, images, audio, and even multimodal tasks.
- Pipelines
  - Text pipelines
    - text-generation: Generate text from a prompt
    - text-classification: Classify text into predefined categories
    - summarization: Create a shorter version of a text while preserving key information
    - translation: Translate text from one language to another
    - zero-shot-classification: Classify text without prior training on specific labels
    - feature-extraction: Extract vector representations of text
  - Image pipelines
    - image-to-text: Generate text descriptions of images
    - image-classification: Identify objects in an image
    - object-detection: Locate and identify objects in images
  - Audio pipelines
    - automatic-speech-recognition: Convert speech to text
    - audio-classification: Classify audio into categories
    - text-to-speech: Convert text to spoken audio
  - Multimodal pipelines
    - image-text-to-text: Respond to an image based on a text prompt

- Classification: Model predicts among predefined labels it was trained on.
- Zero-shot classification: Model can classify into new, unseen labels provided at runtime, without additional training.

- 002 Classified : Classifies text as positive or negative.
  - Can pass single or multiple parameters
- 002 Zero Classified : Classifies for unseen labels.
- 002 Text generation : uses an input prompt to generate text.
- 002 Mask filling : fill in the blanks in a given text.
- Named entity recognition : task where the model has to find which parts of the input text correspond to entities such as persons, locations, or organizations.
- Question answering : The question-answering pipeline answers questions using information from a given context:
- Summarization : reducing a text into a shorter text while keeping all (or most) of the important aspects referenced in the text.
- Translation : language translation
- Image and audio pipelines : can also work with images and audio
  - Image classification
  - Automatic speech recognition


- Combining data from multiple sources
  - One powerful application of Transformer models is their ability to combine and process data from multiple sources.
    - Search across multiple databases or repositories
    - Consolidate information from different formats (text, images, audio)
    - Create a unified view of related information


