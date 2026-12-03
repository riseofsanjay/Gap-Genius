"""
Stage B – Text Encoding
TF-IDF + Truncated SVD pipeline: a fast stand-in for BERT / MPNet that
preserves the semantic clustering behaviour needed by downstream modules.

To swap in real transformers later, replace `fit` / `transform` with a
sentence-transformers model (see FUTURE WORK comment at the bottom).
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
import numpy as np


class TextEncoder:
    def __init__(self, n_components: int = 256):
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 3), min_df=1, max_df=0.95, sublinear_tf=True
        )
        self.svd = TruncatedSVD(n_components=n_components, random_state=42)
        self._fitted = False

    def fit(self, texts: list[str]) -> "TextEncoder":
        tfidf = self.vectorizer.fit_transform(texts)
        self.svd.fit(tfidf)
        self._fitted = True
        return self

    def transform(self, texts: list[str]) -> np.ndarray:
        if not self._fitted:
            raise RuntimeError("Call fit() before transform().")
        tfidf = self.vectorizer.transform(texts)
        return self.svd.transform(tfidf)

    def fit_transform(self, texts: list[str]) -> np.ndarray:
        tfidf = self.vectorizer.fit_transform(texts)
        embeddings = self.svd.fit_transform(tfidf)
        self._fitted = True
        return embeddings


# ---------------------------------------------------------------------------
# FUTURE WORK – Transformer swap-in
# ---------------------------------------------------------------------------
# from sentence_transformers import SentenceTransformer
#
# class TransformerEncoder:
#     def __init__(self, model_name="sentence-transformers/all-mpnet-base-v2"):
#         self.model = SentenceTransformer(model_name)
#
#     def fit(self, texts):          return self   # no training needed
#     def transform(self, texts):    return self.model.encode(texts, show_progress_bar=True)
#     def fit_transform(self, texts): return self.transform(texts)
