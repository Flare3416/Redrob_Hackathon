"""
Similarity computation utilities.
Handles cosine similarity calculation and JD vector building.
"""

import math
from .normalization import normalize_token


def build_jd_vector(jd_skills, vocab):
    """
    Build a binary vector for a job description.
    
    Args:
        jd_skills: List of skill strings from JD
        vocab: List of vocabulary terms (in order)
    
    Returns:
        Binary vector (1 if skill in JD, 0 otherwise)
    """
    idx = {v: i for i, v in enumerate(vocab)}
    vec = [0] * len(vocab)
    
    for s in jd_skills:
        norm = normalize_token(s)
        if norm and norm in idx:
            vec[idx[norm]] = 1
    
    return vec


def dot_product(a, b):
    """Compute dot product of two vectors."""
    return sum(x * y for x, y in zip(a, b))


def euclidean_norm(a):
    """Compute Euclidean norm (magnitude) of a vector."""
    return math.sqrt(sum(x * x for x in a))


def cosine_similarity(a, b):
    """
    Compute cosine similarity between two vectors.
    
    Cosine(A, B) = (A · B) / (|A| × |B|)
    
    Args:
        a: Resume TF-IDF vector
        b: JD binary vector
    
    Returns:
        Cosine similarity score (0 to 1)
    """
    na = euclidean_norm(a)
    nb = euclidean_norm(b)
    
    if na == 0 or nb == 0:
        return 0.0
    
    return dot_product(a, b) / (na * nb)
