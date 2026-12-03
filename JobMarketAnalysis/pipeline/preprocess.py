"""
Stage A – Text Preprocessing
Lowercasing, punctuation normalization, stopword filtering, tokenization.
"""

import re

STOPWORDS = set("""
a an and are as at be by for from has have in is it
of on or that the to was were will with we you our your
""".split())


def preprocess(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s\.\+/#]", " ", text)
    tokens = [t for t in text.split() if t not in STOPWORDS and len(t) > 1]
    return " ".join(tokens)
