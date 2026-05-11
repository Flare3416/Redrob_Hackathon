"""
Skill normalization utilities for resume matching.
Handles tokenization, lowercasing, alias mapping, and deduplication.
"""

import re
from .aliases import SKILL_ALIASES


def normalize_token(token):
    """
    Normalize a single token to its canonical form using SKILL_ALIASES.
    
    Strategy: Try multi-word phrases first, then progressively simplify the token.
    This ensures "machine learning" matches before "machine" alone.
    """
    t = token.strip().lower()
    if not t:
        return None
    
    # Stage 1: Try exact match with common character replacements
    # This handles cases like "vue.js" -> "vue js" or "rest-api" -> "rest api"
    candidates_stage1 = [
        t,                           # Original as-is
        t.replace("_", " "),        # Underscore -> space (for multi-word)
        t.replace("-", " "),        # Hyphen -> space (for multi-word)
        t.replace("/", " "),        # Slash -> space (for multi-word)
        t.replace(".", " "),        # Dot -> space (for multi-word)
    ]
    
    for candidate in candidates_stage1:
        if candidate in SKILL_ALIASES:
            return SKILL_ALIASES[candidate]
    
    # Stage 2: Try removing punctuation entirely
    # This handles cases like "C++" or "UI/UX"
    candidates_stage2 = [
        t.replace(" ", ""),         # Remove spaces
        t.replace("-", ""),         # Remove hyphens
        t.replace(".", ""),         # Remove dots
        t.replace("/", ""),         # Remove slashes
        t.replace("_", ""),         # Remove underscores
    ]
    
    for candidate in candidates_stage2:
        if candidate in SKILL_ALIASES:
            return SKILL_ALIASES[candidate]
    
    # Stage 3: Remove non-alphanumeric characters (more aggressive)
    c_clean = re.sub(r"[^a-z0-9 ]+", "", t)
    if c_clean in SKILL_ALIASES:
        return SKILL_ALIASES[c_clean]
    
    # Stage 4: Remove all non-alphanumeric characters (including spaces)
    c_nospace = re.sub(r"[^a-z0-9]+", "", t)
    if c_nospace in SKILL_ALIASES:
        return SKILL_ALIASES[c_nospace]
    
    return None


def normalize_skills(raw_skills):
    """
    Normalize and deduplicate raw skill string.
    
    Steps:
    1. Split on commas
    2. Normalize each token
    3. Discard unknown tokens
    4. Deduplicate while preserving order
    """
    # Split on commas
    parts = [p.strip() for p in raw_skills.split(",")]
    normalized = []
    
    for p in parts:
        if not p:
            continue
        # Match longest multi-word phrases first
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
