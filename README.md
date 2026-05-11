# Resume Matching Engine - Redrob AI Campus Hackathon

A high-performance resume matching system that matches candidate resumes to job descriptions using **TF-IDF** and **cosine similarity**.

## 📋 Overview

This system processes:
- **10 resumes** from Indian university students
- **3 job descriptions** from Korean technology companies
- Outputs **top 3 matching candidates** per job description with similarity scores

## 🎯 Algorithm

### Pipeline
1. **Skill Normalization** - Clean & standardize noisy skill data
2. **Deduplication** - Remove duplicate skills per resume
3. **Vocabulary Building** - Create shared vocabulary from all resumes
4. **TF-IDF Computation** - Generate resume vectors
5. **JD Vectors** - Create binary vectors for job descriptions
6. **Cosine Similarity** - Compute similarity scores
7. **Ranking** - Sort by score, break ties alphabetically

### Key Formulas

**Term Frequency (TF)**
```
TF(skill, resume) = 1 / N_unique_skills
```

**Inverse Document Frequency (IDF)**
```
IDF(skill) = ln(10 / df(skill))
```

**TF-IDF**
```
TF-IDF = TF × IDF
```

**Cosine Similarity**
```
Cosine(A, B) = (A · B) / (|A| × |B|)
```

## 📁 Project Structure

```
Redrob_Hackathon/
├── resume_matcher.py          # Main execution script
├── data/
│   ├── __init__.py
│   ├── resume.py              # 10 resume datasets
│   └── jds.py                 # 3 job descriptions
├── utils/
│   ├── __init__.py
│   ├── aliases.py             # SKILL_ALIASES mapping (48 skills)
│   ├── normalization.py       # Skill normalization & deduplication
│   ├── tfidf.py               # TF-IDF computation
│   └── similarity.py          # Cosine similarity calculation
├── results.txt                # Output file
├── README.md                  # This file
└── .gitignore                 # Git ignore rules
```

## 🚀 Usage

### Run the Program
```bash
python3 resume_matcher.py
```

### Output Format
```
JD-1 — Kakao (ML Engineer)
Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.40)

JD-2 — Naver (Backend Engineer)
Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)

JD-3 — Line (Frontend Engineer)
Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
```

Results are automatically saved to `results.txt`.

## 🔧 Key Improvements & Features

### Normalization Strategy
- **Multi-stage matching**: Tries exact matches before progressively simplifying tokens
- **Smart punctuation handling**: Converts hyphens/dots to spaces for multi-word phrases (e.g., "rest-api" → "rest api")
- **Fallback strategies**: Regex cleaning for edge cases and typos
- **Handles typos**: "Pyhton" → "python", "JavaScrpit" → "javascript"

### Error Handling & Validation
- **Data validation**: Checks for 10 resumes and 3 JDs with required fields
- **Results validation**: Type checking and range verification for scores
- **Graceful error messages**: Informative error reporting with exit codes
- **Verbose progress indicators**: Step-by-step execution feedback

### Code Quality
- **Modular architecture**: Clear separation of concerns across modules
- **Package structure**: Proper `__init__.py` files for import management
- **Comprehensive docstrings**: Detailed function documentation
- **Type safety**: Input validation throughout
- **No external dependencies**: Uses only Python standard library

## 📊 Results

| Job Description | Top Candidate | Score | 2nd Place | 3rd Place |
|---|---|---|---|---|
| JD-1 (ML Engineer - Kakao) | Sneha Patel | 0.57 | Karan Mehta (0.53) | Arjun Sharma (0.40) |
| JD-2 (Backend - Naver) | Rahul Gupta | 0.81 | Ananya Krishnan (0.28) | Deepika Rao (0.19) |
| JD-3 (Frontend - Line) | Aditya Kumar | 0.67 | Priya Nair (0.58) | Ananya Krishnan (0.35) |

## 🛠️ Technical Details

### Requirements
- Python 3.6+
- Standard library only (math, re)

### Supported Skills (48 total)
**Languages**: Python, Java, JavaScript, TypeScript, C++, R, Kotlin

**ML/Data**: Machine Learning, Deep Learning, TensorFlow, PyTorch, Keras, XGBoost, Pandas, Numpy, NLP, BERT, Feature Engineering, Statistics, Regression, Clustering, Data Visualization

**Web**: React, Vue, Node.js, Flask, Spring Boot, REST API, GraphQL, Redux, Jest, Tailwind, HTML/CSS

**Databases**: SQL, MySQL, PostgreSQL, MongoDB, Redis

**DevOps**: Docker, Kubernetes, CI/CD, AWS

**Mobile**: Android, Firebase

**Other**: Algorithms, Data Structures, Competitive Programming, UI/UX, Figma

## 📝 How to Submit

### Push to GitHub
```bash
git init
git add .
git commit -m "Resume Matching Engine - Redrob AI Hackathon"
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

### Submit Form
Complete the Google Form with:
- Email: ujjwal1707@gmail.com
- Full Name: Ujjwal Kumar
- Scholar ID: 02114803123
- **JD-1 Result**: Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.40)
- **JD-2 Result**: Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)
- **JD-3 Result**: Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
- **GitHub Repository Link**: Your public repo URL

## 📄 License

Submission for Redrob AI Campus Hackathon 2026
