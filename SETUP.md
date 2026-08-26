# Quick Setup Guide

Get the Resume Parser running in 5 minutes.

## Option 1: Local Python (Recommended for Development)

### Prerequisites
- Python 3.8+
- Git

### Installation
```bash
# 1. Clone repo
git clone https://github.com/yourusername/resume-parser.git
cd resume-parser

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Try it out!
python cli.py preview sample_resume.txt
```

### Run CLI
```bash
# Parse a resume
python cli.py parse resume.pdf --pretty

# Preview (human-readable)
python cli.py preview resume.pdf

# Match against job description
python cli.py match resume.pdf job.txt --threshold 0.7
```

### Run Tests
```bash
pytest test_extractor.py -v
```

### Run API Server
```bash
python api.py
# Open http://localhost:8000/docs
```

---

## Option 2: Docker (Recommended for Production)

### Prerequisites
- Docker
- Docker Compose

### Installation
```bash
# 1. Clone repo
git clone https://github.com/yourusername/resume-parser.git
cd resume-parser

# 2. Start services
docker-compose up

# 3. API available at http://localhost:8000
# 4. Docs at http://localhost:8000/docs
```

### Stop
```bash
docker-compose down
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'pdfplumber'"
```bash
pip install -r requirements.txt
```

### "Permission denied" on Linux/Mac
```bash
chmod +x cli.py
```

### Port 8000 already in use
```bash
# Change port in api.py or use environment variable
uvicorn api:app --port 8001
```

### PDF parsing issues
- Check file is valid PDF
- Try TXT format instead
- File permissions: `chmod 644 file.pdf`

---

## What's Next?

- ✅ **Try CLI:** `python cli.py preview sample_resume.txt`
- ✅ **Run Tests:** `pytest test_extractor.py`
- ✅ **Use API:** `python api.py` then visit `/docs`
- ✅ **Read Docs:** Check README.md for full guide
- ✅ **Contribute:** See CONTRIBUTING.md for guidelines

---

Need help? [Open an issue](https://github.com/yourusername/resume-parser/issues)
