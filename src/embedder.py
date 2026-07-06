"""
embedder.py

Sentence Transformer embedding module.

Responsibilities:
- Load embedding model once
- Encode Job Descriptions
- Encode Resumes
- Batch encoding support
"""

from sentence_transformers import SentenceTransformer
import numpy as np

from src.config import EMBEDDING_MODEL


class Embedder:

    _model = None

    def __init__(self):

        if Embedder._model is None:

            print(f"Loading embedding model: {EMBEDDING_MODEL}")

            Embedder._model = SentenceTransformer(
                EMBEDDING_MODEL
            )

    @property
    def model(self):
        return Embedder._model

    # --------------------------------------------------
    # Encode Single Text
    # --------------------------------------------------

    def encode(self, text):

        if not text:

            return np.zeros(
                self.model.get_sentence_embedding_dimension()
            )

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding

    # --------------------------------------------------
    # Encode Multiple Texts
    # --------------------------------------------------

    def encode_batch(self, texts):

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            batch_size=16,
            show_progress_bar=False
        )

        return embeddings

    # --------------------------------------------------
    # Embedding Dimension
    # --------------------------------------------------

    def embedding_dimension(self):

        return self.model.get_sentence_embedding_dimension()