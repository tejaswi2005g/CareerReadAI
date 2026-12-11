from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


_model = None


def get_model():
    global _model
    if _model is None:
        print("Loading SBERT model (all-MiniLM-L6-v2)...")
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def compute_semantic_similarity(resume_text, jd_texts):
    if not resume_text or not jd_texts:
        return 0.0

    model = get_model()

    resume_embedding = model.encode([resume_text])
    jd_embeddings = model.encode(jd_texts)

    jd_profile_embedding = np.mean(jd_embeddings, axis=0, keepdims=True)

    similarity = cosine_similarity(resume_embedding, jd_profile_embedding)[0][0]

    return float(max(0.0, min(1.0, similarity)))
