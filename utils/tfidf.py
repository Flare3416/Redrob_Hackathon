"""
TF-IDF computation utilities.
Handles vocabulary construction and TF-IDF vector generation.
"""

import math


def build_vocabulary(resumes_normalized):
    """
    Build a shared vocabulary from all normalized resume skills.
    
    Args:
        resumes_normalized: List of dicts with 'skills' key containing skill lists
    
    Returns:
        List of skill strings sorted alphabetically
    """
    vocab = set()
    for r in resumes_normalized:
        for s in r["skills"]:
            vocab.add(s)
    vocab_list = sorted(vocab)
    return vocab_list


def compute_tf_idf(resumes_normalized, vocab):
    """
    Compute TF-IDF vectors for all resumes.
    
    TF(skill, resume) = 1 / N_unique_skills (since each skill appears once after dedup)
    IDF(skill) = ln(10 / df(skill))
    
    Args:
        resumes_normalized: List of dicts with 'id', 'name', 'skills'
        vocab: List of vocabulary terms
    
    Returns:
        Tuple of (vectors list, idf dict)
        vectors: List of dicts with 'id', 'name', 'vec' (TF-IDF vector)
        idf: Dict mapping skill -> IDF value
    """
    # vocab -> index mapping
    idx = {v: i for i, v in enumerate(vocab)}
    N_docs = len(resumes_normalized)
    
    # Calculate document frequency (df)
    df = {v: 0 for v in vocab}
    for r in resumes_normalized:
        for s in r["skills"]:
            if s in df:
                df[s] += 1
    
    # Calculate IDF: ln(N_docs / df(skill))
    idf = {v: math.log(N_docs / df[v]) if df[v] > 0 else 0.0 for v in vocab}
    
    # Compute TF-IDF vectors for each resume
    vectors = []
    for r in resumes_normalized:
        n_unique = len(r["skills"]) if len(r["skills"]) > 0 else 1
        # TF = 1 / N_unique (each canonical skill appears at most once)
        tf = {s: (1.0 / n_unique) for s in r["skills"]}
        
        # Build vector
        vec = [0.0] * len(vocab)
        for s, tfval in tf.items():
            if s in idx:
                vec[idx[s]] = tfval * idf[s]
        
        vectors.append({
            "id": r["id"],
            "name": r["name"],
            "vec": vec
        })
    
    return vectors, idf
