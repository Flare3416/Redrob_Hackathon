Resume Matching Engine

This repository implements the Resume Matching Engine for the Redrob AI Campus Hackathon.

Files:
- aliases.py: `SKILL_ALIASES` mapping (use exactly as provided)
- data/resumes.json: 10 resume entries (raw skills)
- data/jds.json: 3 job descriptions
- resume_matcher.py: main script to normalize, compute TF-IDF, build JD vectors, compute cosine similarities, and output top-3 per JD
- run.sh: simple run script
- results.txt: final formatted output

How to run:

chmod +x run.sh
./run.sh

Publishing:
- Initialize a git repo, commit, and push to GitHub. Example:

```bash
git init
git add .
git commit -m "Add resume matching engine"
# create repo on GitHub then:
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```
