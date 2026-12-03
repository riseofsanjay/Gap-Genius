"""
Stage C – ConTeXT-match Skill Extraction
Embeds ESCO skill labels into the same semantic space as job descriptions,
then matches via cosine similarity — an efficient approximation of the
contrastive learning objective described in the paper.
"""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class SkillExtractor:
    def __init__(self, encoder, esco_skills: list[str]):
        self.encoder = encoder
        self.esco_skills = esco_skills
        self.skill_vecs: np.ndarray | None = None

    def fit(self) -> "SkillExtractor":
        """Pre-compute ESCO skill embeddings once."""
        self.skill_vecs = self.encoder.transform(
            [s.lower() for s in self.esco_skills]
        )
        return self

    def extract(self, job_emb: np.ndarray, job_text: str = "",
                threshold: float = 0.25, top_k: int = 6) -> list[str]:
        """
        Hybrid extraction:
        1. Exact substring match against clean job text (high precision).
        2. Cosine similarity against ESCO embeddings (high recall).
        Results are merged, exact matches always kept.
        """
        # -- exact matches
        clean = job_text.lower()
        exact = {s for s in self.esco_skills if s.lower() in clean}

        # -- cosine similarity
        sims = cosine_similarity(job_emb.reshape(1, -1), self.skill_vecs)[0]
        ranked = np.argsort(-sims)
        cosine_picks = [
            self.esco_skills[i] for i in ranked[:top_k]
            if sims[i] >= threshold
        ]

        # -- merge: exact first, then cosine, deduplicated
        seen = set()
        result = []
        for s in list(exact) + cosine_picks:
            if s not in seen:
                seen.add(s)
                result.append(s)
        return result

    def extract_all(self, job_embeddings: np.ndarray,
                    job_texts: list[str] | None = None, **kwargs) -> list[list[str]]:
        if job_texts is None:
            job_texts = [""] * len(job_embeddings)
        return [
            self.extract(emb, job_text=text, **kwargs)
            for emb, text in zip(job_embeddings, job_texts)
        ]

    # ------------------------------------------------------------------
    # Evaluation
    # ------------------------------------------------------------------
    def evaluate(self, pred_skills: list[list[str]], true_skills: list[list[str]]) -> dict:
        precisions, recalls, f1s = [], [], []
        for pred, true in zip(pred_skills, true_skills):
            pred_set = {s.lower() for s in pred}
            true_set = {s.lower() for s in true}
            tp = len(pred_set & true_set)
            p = tp / len(pred_set) if pred_set else 0.0
            r = tp / len(true_set) if true_set else 0.0
            f = 2 * p * r / (p + r) if (p + r) > 0 else 0.0
            precisions.append(p)
            recalls.append(r)
            f1s.append(f)
        return {
            "precision": float(np.mean(precisions)),
            "recall":    float(np.mean(recalls)),
            "f1":        float(np.mean(f1s)),
        }
