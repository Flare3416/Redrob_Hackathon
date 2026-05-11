#!/usr/bin/env python3
"""
Resume Matching Engine for Redrob AI Campus Hackathon.
Matches resumes to job descriptions using TF-IDF and cosine similarity.
"""

import sys
from pathlib import Path

# Add utils to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.normalization import normalize_skills
from utils.tfidf import build_vocabulary, compute_tf_idf
from utils.similarity import build_jd_vector, cosine_similarity
from data.resume import RESUMES
from data.jds import JOBS


def validate_data():
    """Validate that input data is properly loaded and formatted."""
    if not RESUMES or len(RESUMES) != 10:
        raise ValueError(f"Expected 10 resumes, got {len(RESUMES)}")
    
    if not JOBS or len(JOBS) != 3:
        raise ValueError(f"Expected 3 job descriptions, got {len(JOBS)}")
    
    # Validate resume structure
    for r in RESUMES:
        if not all(k in r for k in ["id", "name", "skills"]):
            raise ValueError(f"Resume missing required fields: {r}")
        if not isinstance(r["skills"], str):
            raise ValueError(f"Resume skills must be string, got {type(r['skills'])}")
    
    # Validate JD structure
    for jd in JOBS:
        if not all(k in jd for k in ["id", "company", "role", "required_skills", "preferred_skills"]):
            raise ValueError(f"JD missing required fields: {jd}")
        if not isinstance(jd["required_skills"], list):
            raise ValueError(f"JD required_skills must be list")
        if not isinstance(jd["preferred_skills"], list):
            raise ValueError(f"JD preferred_skills must be list")
    
    print(f"✓ Data validation passed ({len(RESUMES)} resumes, {len(JOBS)} JDs)", file=sys.stderr)


def validate_results(results):
    """Validate that results are properly formatted."""
    if not results or len(results) != 3:
        raise ValueError(f"Expected 3 results, got {len(results)}")
    
    for res in results:
        if not all(k in res for k in ["id", "company", "role", "top3"]):
            raise ValueError(f"Result missing required fields: {res}")
        if len(res["top3"]) != 3:
            raise ValueError(f"Result {res['id']} has {len(res['top3'])} candidates, expected 3")
        
        for entry in res["top3"]:
            if not all(k in entry for k in ["name", "score"]):
                raise ValueError(f"Candidate entry missing fields: {entry}")
            if not isinstance(entry["score"], float):
                raise ValueError(f"Candidate score must be float, got {type(entry['score'])}")
            if not (0 <= entry["score"] <= 1):
                raise ValueError(f"Candidate score out of range [0, 1]: {entry['score']}")
    
    print(f"✓ Results validation passed", file=sys.stderr)


def main():
    """Main execution function with error handling."""
    try:
        # Validate input data
        validate_data()
        
        # Use imported RESUMES and JOBS from data modules
        resumes = RESUMES
        jds = JOBS

        # Step 1: Normalize all resume skills
        print("Step 1: Normalizing resume skills...", file=sys.stderr)
        resumes_normalized = []
        for r in resumes:
            skills = normalize_skills(r["skills"])
            resumes_normalized.append({
                "id": r["id"],
                "name": r["name"],
                "skills": skills
            })

        # Step 2: Build vocabulary from normalized resume skills
        print("Step 2: Building vocabulary...", file=sys.stderr)
        vocab = build_vocabulary(resumes_normalized)
        print(f"  → Vocabulary: {len(vocab)} unique skills", file=sys.stderr)

        # Step 3: Compute TF-IDF vectors for resumes
        print("Step 3: Computing TF-IDF vectors...", file=sys.stderr)
        tfidf_vectors, idf = compute_tf_idf(resumes_normalized, vocab)

        # Step 4: Process each job description
        print("Step 4: Computing similarity scores...", file=sys.stderr)
        results = []
        for jd in jds:
            # Combine required and preferred skills
            all_jd_skills = jd["required_skills"] + jd["preferred_skills"]
            
            # Build binary vector for this JD
            jd_vec = build_jd_vector(all_jd_skills, vocab)
            
            # Compute cosine similarity for all resumes
            scores = []
            for rv in tfidf_vectors:
                score = cosine_similarity(rv["vec"], jd_vec)
                scores.append({"name": rv["name"], "score": score})
            
            # Sort by score (descending), then by name (alphabetically) for ties
            scores.sort(key=lambda x: (-x["score"], x["name"]))
            top3 = scores[:3]
            
            results.append({
                "id": jd["id"],
                "company": jd["company"],
                "role": jd["role"],
                "top3": top3
            })

        # Validate results
        validate_results(results)

        # Step 5: Format and output results
        print("Step 5: Formatting results...", file=sys.stderr)
        lines = []
        for res in results:
            header = f"{res['id']} — {res['company']} ({res['role']})"
            lines.append(header)
            entries = [f"{t['name']}({t['score']:.2f})" for t in res["top3"]]
            lines.append(", ".join(entries))
            lines.append("")

        output = "\n".join(lines)
        print(output)
        
        # Write to results.txt
        with open("results.txt", "w") as f:
            f.write(output)
        
        print(f"✓ Results saved to results.txt", file=sys.stderr)
        
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
