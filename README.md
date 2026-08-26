# Resume Parser & Skill Extractor

Extract structured data from resumes in PDF and TXT formats. Powered by NLP and built with Python, FastAPI, and spaCy.

**Features:**
- 📄 Parse PDF and TXT resumes
- 🎯 Extract: name, email, phone, skills, experience, education
- 🔍 Match resume skills against job descriptions
- 📊 CLI tool + REST API
- ⚡ Fast and lightweight
- 🛡️ Type-safe with Pydantic models

---

## Installation

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/resume-parser.git
cd resume-parser
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download spaCy model (optional, for NLP features)
```bash
python -m spacy download en_core_web_sm
```

---

## Quick Start

### Using the CLI

#### Parse a resume
```bash
python cli.py parse resume.pdf --pretty
```

**Output:**
```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+1 (555) 123-4567",
  "skills": ["python", "javascript", "react", "fastapi", "postgresql"],
  "experience": [
    {
      "role": "Senior Software Engineer",
      "company": "TechCorp",
      "duration": "2020-2023"
    }
  ],
  "education": [
    {
      "degree": "B.Tech in Computer Science",
      "institution": "IIT Delhi",
      "year": "2020"
    }
  ]
}
```

#### Preview resume (human-readable)
```bash
python cli.py preview resume.pdf
```

**Output:**
```
==================================================
RESUME PARSER - PREVIEW
==================================================

📄 Name: John Doe
📧 Email: john.doe@example.com
📱 Phone: +1 (555) 123-4567

🔧 Skills (12)
   • fastapi
   • javascript
   • postgresql
   • python
   • react

💼 Experience (2)
   1. Senior Software Engineer
      @ TechCorp
      2020-2023
   2. Junior Developer
      @ StartupXYZ
      2018-2020

🎓 Education (2)
   • B.Tech in Computer Science
     IIT Delhi
     (2020)
   • Diploma in IT
     Delhi Technological University
     (2016)

==================================================
```

#### Match resume against job description
```bash
python cli.py match resume.pdf job_description.txt --threshold 0.7
```

**Output:**
```
==================================================
SKILL MATCH ANALYSIS
==================================================

Match Score: 85.0%

✓ Matched Skills (17)
   • aws
   • docker
   • fastapi
   • git
   • javascript
   • kubernetes
   • postgresql
   • python
   • react
   • redis
   • typescript
   ... and 6 more

✗ Missing Skills (3)
   • golang
   • rust
   • tensorflow

✓ Match meets threshold (70.0%)

==================================================
```

---

## Using the API

### Start the server
```bash
python api.py
```

Server runs at: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### Endpoints

#### 1. Parse Resume
**POST** `/parse`

Upload a resume file and get structured data.

**Example (cURL):**
```bash
curl -X POST "http://localhost:8000/parse" \
  -H "accept: application/json" \
  -F "file=@resume.pdf"
```

**Example (Python):**
```python
import requests

with open("resume.pdf", "rb") as f:
    files = {"file": f}
    response = requests.post("http://localhost:8000/parse", files=files)
    data = response.json()
    print(data)
```

**Response:**
```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+1 (555) 123-4567",
  "skills": ["python", "javascript", "react"],
  "experience": [...],
  "education": [...]
}
```

#### 2. Match Skills
**POST** `/match`

Match resume against a job description.

**Example (cURL):**
```bash
curl -X POST "http://localhost:8000/match" \
  -F "file=@resume.pdf" \
  -F "job_description=Python developer with FastAPI experience" \
  -F "threshold=0.6"
```

**Example (Python):**
```python
import requests

with open("resume.pdf", "rb") as f:
    files = {"file": f}
    data = {
        "job_description": "We need a Python engineer with React and Docker experience",
        "threshold": 0.7
    }
    response = requests.post("http://localhost:8000/match", files=files, data=data)
    result = response.json()
    print(f"Match Score: {result['match_score']}")
    print(f"Matched: {result['matched_skills']}")
    print(f"Missing: {result['missing_skills']}")
```

**Response:**
```json
{
  "match_score": 0.85,
  "matched_skills": ["python", "react", "docker", "fastapi"],
  "missing_skills": ["kubernetes", "go"],
  "meets_threshold": true
}
```

#### 3. Get Available Skills
**GET** `/skills`

Get the complete list of skills in the database.

```bash
curl http://localhost:8000/skills
```

**Response:**
```json
{
  "total": 120,
  "skills": ["angular", "aws", "azure", "bash", "docker", ...]
}
```

---

## Project Structure

```
resume-parser/
├── extractor.py           # Core extraction logic
├── cli.py                 # Command-line interface
├── api.py                 # FastAPI application
├── test_extractor.py      # Unit tests
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

---

## Supported Skills Database

Currently supports **120+ technical skills** across:
- **Languages:** Python, JavaScript, Java, Go, Rust, etc.
- **Web/Frontend:** React, Vue, Angular, Next.js, etc.
- **Backend:** Django, Flask, FastAPI, Node.js, etc.
- **Data:** Pandas, NumPy, Spark, TensorFlow, PyTorch, etc.
- **Cloud:** AWS, Azure, GCP, Heroku, etc.
- **DevOps:** Docker, Kubernetes, Terraform, Jenkins, etc.

*Customize by editing `SKILLS_DATABASE` in `extractor.py`*

---

## Testing

Run unit tests:
```bash
pytest test_extractor.py -v
```

Test specific test class:
```bash
pytest test_extractor.py::TestEmailExtraction -v
```

---

## Examples

### Example 1: Bulk Resume Processing
```python
from extractor import ResumeExtractor
import json

extractor = ResumeExtractor()

# Parse multiple resumes
resumes = ["resume1.pdf", "resume2.pdf", "resume3.txt"]
results = []

for resume in resumes:
    result = extractor.parse(resume)
    results.append({
        "file": resume,
        "data": result
    })

# Save to JSON
with open("parsed_resumes.json", "w") as f:
    json.dump(results, f, indent=2)
```

### Example 2: Find Top Skills Across Resumes
```python
from extractor import ResumeExtractor
from collections import Counter

extractor = ResumeExtractor()
all_skills = []

for resume in ["resume1.pdf", "resume2.pdf", "resume3.pdf"]:
    data = extractor.parse(resume)
    all_skills.extend(data["skills"])

skill_counts = Counter(all_skills)
print("Top 10 Skills:")
for skill, count in skill_counts.most_common(10):
    print(f"  {skill}: {count}")
```

### Example 3: Grade Candidates
```python
from extractor import ResumeExtractor

extractor = ResumeExtractor()
job_description = "We're looking for a Python/FastAPI backend engineer with Docker/K8s experience"

candidates = ["alice.pdf", "bob.pdf", "charlie.pdf"]

for candidate in candidates:
    resume = extractor.parse(candidate)
    job_skills = extractor.extract_skills(job_description)
    resume_skills = set(resume["skills"])
    
    matched = resume_skills.intersection(set(job_skills))
    score = len(matched) / len(job_skills) if job_skills else 0
    
    print(f"{candidate}: {score:.0%} match - Skills: {', '.join(sorted(matched))}")
```

---

## Limitations & Future Improvements

### Current Limitations:
- Skills database is curated (not ML-based)
- Date extraction is regex-based (could be more robust)
- No support for scanned PDFs (OCR)
- Experience/education extraction is heuristic-based

### Planned Improvements:
- [ ] OCR support for scanned resumes
- [ ] spaCy NER for entity extraction
- [ ] Custom skills model per industry
- [ ] LinkedIn/GitHub profile parsing
- [ ] Resume ATS score
- [ ] Multi-language support

---

## Contributing

Found a bug or want to add a feature? 

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

MIT License - feel free to use this for personal and commercial projects.

---

## Questions?

- Open an issue on GitHub
- Check out the API docs at `/docs` when running the server

---

**Built with ❤️ by [Your Name]**

**Links:**
- [GitHub](https://github.com/yourusername/resume-parser)
- [LinkedIn](https://linkedin.com/in/yourprofile)
- [Portfolio](https://yourportfolio.com)
