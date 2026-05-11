#!/usr/bin/env python3
import json
import math
import re
from aliases import SKILL_ALIASES

DATA_RESUMES = "data/resumes.json"
DATA_JDS = "data/jds.json"


def normalize_token(token):
    t = token.strip().lower()
    if not t:
        return None
    # Candidates: original, remove spaces, remove hyphens, remove dots, remove slashes
    candidates = [t, t.replace(" ", ""), t.replace("-", ""), t.replace(".", ""), t.replace("/", ""), t.replace("_", "")]
    for c in candidates:
        if c in SKILL_ALIASES:
            return SKILL_ALIASES[c]
    # also try removing non-alphanumeric characters
    c2 = re.sub(r"[^a-z0-9 ]+", "", t)
    if c2 in SKILL_ALIASES:
        return SKILL_ALIASES[c2]
    c3 = c2.replace(" ", "")
    if c3 in SKILL_ALIASES:
        return SKILL_ALIASES[c3]
    return None


def normalize_skills(raw_skills):
    # Split on commas
    parts = [p.strip() for p in raw_skills.split(",")]
    normalized = []
    for p in parts:
        if not p:
            continue
        # Match longest multi-word phrases first is naturally handled because we check candidates including spaces
        tok = normalize_token(p)
        if tok:
            normalized.append(tok)
    # Deduplicate while preserving order
    seen = set()
    dedup = []
    for s in normalized:
        if s not in seen:
            seen.add(s)
            dedup.append(s)
    return dedup


def build_vocabulary(resumes_normalized):
    vocab = set()
    for r in resumes_normalized:
        for s in r["skills"]:
            vocab.add(s)
    vocab_list = sorted(vocab)
    return vocab_list


def compute_tf_idf(resumes_normalized, vocab):
    # vocab -> index
    idx = {v: i for i, v in enumerate(vocab)}
    N_docs = len(resumes_normalized)
    # df counts
    df = {v: 0 for v in vocab}
    for r in resumes_normalized:
        for s in r["skills"]:
            if s in df:
                df[s] += 1
    # idf
    idf = {v: math.log(N_docs / df[v]) if df[v] > 0 else 0.0 for v in vocab}
    # TF-IDF vectors
    vectors = []
    for r in resumes_normalized:
        n_unique = len(r["skills"]) if len(r["skills"])>0 else 1
        tf = {s: (1.0 / n_unique) for s in r["skills"]}
        vec = [0.0] * len(vocab)
        for s, tfval in tf.items():
            if s in idx:
                vec[idx[s]] = tfval * idf[s]
        vectors.append({"id": r["id"], "name": r["name"], "vec": vec})
    return vectors, idf


def build_jd_vector(jd_skills, vocab):
    idx = {v: i for i, v in enumerate(vocab)}
    vec = [0] * len(vocab)
    for s in jd_skills:
        norm = normalize_token(s)
        if norm and norm in idx:
            vec[idx[norm]] = 1
    return vec


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def cosine(a, b):
    na = norm(a)
    nb = norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return dot(a, b) / (na * nb)


def main():
    resumes = json.load(open(DATA_RESUMES))
    jds = json.load(open(DATA_JDS))

    resumes_normalized = []
    for r in resumes:
        skills = normalize_skills(r["raw_skills"])
        resumes_normalized.append({"id": r["id"], "name": r["name"], "skills": skills})

    vocab = build_vocabulary(resumes_normalized)

    tfidf_vectors, idf = compute_tf_idf(resumes_normalized, vocab)

    results = []
    for jd in jds:
        jd_vec = build_jd_vector(jd["skills"], vocab)
        scores = []
        for rv in tfidf_vectors:
            score = cosine(rv["vec"], jd_vec)
            scores.append({"name": rv["name"], "score": score})
        # sort: by score desc, tie alphabetical
        scores.sort(key=lambda x: (-x["score"], x["name"]))
        top3 = scores[:3]
        results.append({"jd": jd, "top3": top3})

    # Write results in expected format and to results.txt
    lines = []
    for res in results:
        jd = res["jd"]
        header = f"{jd['id']} — {jd['company']} ({jd['role']})"
        lines.append(header)
        entries = []
        for t in res["top3"]:
            entries.append(f"{t['name']}({t['score']:.2f})")
        lines.append(", ".join(entries))
        lines.append("")

    out_text = "\n".join(lines)
    print(out_text)
    with open("results.txt", "w") as f:
        f.write(out_text)


if __name__ == "__main__":
    main()
