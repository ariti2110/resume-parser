# Contributing to Resume Parser

Thanks for your interest in contributing! This document provides guidelines and instructions.

## How to Contribute

### 1. Report Bugs
Found a bug? [Open an issue](https://github.com/yourusername/resume-parser/issues/new) with:
- Clear title describing the bug
- Step-by-step reproduction
- Expected vs actual behavior
- Python version and OS

### 2. Suggest Features
Have an idea? [Open a feature request](https://github.com/yourusername/resume-parser/issues/new) with:
- Clear use case
- Why it's useful
- Example usage (if applicable)

### 3. Submit Code
Want to code? Follow this workflow:

#### Step 1: Fork & Clone
```bash
git clone https://github.com/yourusername/resume-parser.git
cd resume-parser
```

#### Step 2: Create Branch
```bash
git checkout -b feature/your-feature-name
```

Use descriptive names:
- `feature/add-ocr-support`
- `fix/phone-extraction-regex`
- `docs/api-examples`

#### Step 3: Make Changes
- Write clean, readable code
- Follow PEP 8 style guide
- Add tests for new features
- Update docstrings

#### Step 4: Test Locally
```bash
# Install dev dependencies
pip install -r requirements.txt pytest pytest-cov

# Run tests
pytest test_extractor.py -v

# Check coverage
pytest test_extractor.py --cov=. --cov-report=html
```

#### Step 5: Format Code
```bash
# Format with Black
black .

# Sort imports
isort .

# Run linter
flake8 .
```

#### Step 6: Commit & Push
```bash
git add .
git commit -m "Add: descriptive commit message"
git push origin feature/your-feature-name
```

#### Step 7: Open Pull Request
- Title: Clear description of changes
- Description: Why this change, what it does
- Link related issues: "Closes #123"
- Screenshots/examples if relevant

## Code Style Guide

### Python Style
- Follow [PEP 8](https://pep8.org/)
- Use type hints where applicable
- Write docstrings for functions
- Keep functions focused and small

### Example:
```python
def extract_email(text: str) -> Optional[str]:
    """Extract email address from text.
    
    Args:
        text: Input text to search for email
        
    Returns:
        Email address if found, None otherwise
        
    Example:
        >>> extract_email("Contact: john@example.com")
        'john@example.com'
    """
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(pattern, text)
    return match.group(0) if match else None
```

### Testing
- Write tests for new features
- Use pytest conventions
- Aim for >80% coverage
- Test edge cases and error handling

Example test:
```python
def test_extract_email_valid(extractor):
    """Test email extraction with valid email."""
    result = extractor.extract_email("Contact: alice@example.com")
    assert result == "alice@example.com"

def test_extract_email_invalid(extractor):
    """Test email extraction with no email."""
    result = extractor.extract_email("No email here")
    assert result is None
```

## Project Structure

```
resume-parser/
├── extractor.py              # Core extraction logic
├── cli.py                    # CLI tool
├── api.py                    # FastAPI application
├── test_extractor.py         # Unit tests
├── requirements.txt          # Dependencies
├── Dockerfile                # Docker config
├── docker-compose.yml        # Local dev setup
├── README.md                 # Documentation
└── CONTRIBUTING.md           # This file
```

## Common Contribution Areas

### 1. Improve Skills Database
**File:** `extractor.py` → `SKILLS_DATABASE`

Add missing skills or refine existing categories:
```python
SKILLS_DATABASE = {
    # New category or skills
    "langchain", "llama-index", "vllm",  # LLM frameworks
    "polars",  # New data library
}
```

### 2. Enhance Extraction Logic
**File:** `extractor.py`

Improve extraction methods with better regex, ML models, or heuristics:
- `extract_experience()` - More accurate job title/company parsing
- `extract_education()` - Better degree/institution detection
- `extract_phone()` - Support more phone formats

### 3. Add Features
Popular requests:
- [ ] OCR support for scanned PDFs
- [ ] spaCy NER for better entity extraction
- [ ] ATS score calculation
- [ ] LinkedIn profile parsing
- [ ] Export to ATS format

### 4. Improve Tests
- Add more test cases
- Improve edge case coverage
- Test with real-world resumes

### 5. Documentation
- Add usage examples
- Improve API docs
- Create video tutorials
- Add troubleshooting guide

### 6. Performance
- Optimize extraction speed
- Reduce memory usage
- Add caching where applicable

## Pull Request Checklist

Before submitting:
- [ ] Tests pass locally (`pytest`)
- [ ] Code formatted (`black .`, `isort .`)
- [ ] No linting errors (`flake8 .`)
- [ ] Tests added for new features
- [ ] Docstrings updated
- [ ] README updated (if needed)
- [ ] Commit message is clear

## Getting Help

- **Questions?** Open a [GitHub Discussion](https://github.com/yourusername/resume-parser/discussions)
- **Bug?** [Open an Issue](https://github.com/yourusername/resume-parser/issues)
- **Design?** Discuss in PR comments

## Code of Conduct

Be respectful and constructive. We're all learning!

---

**Thank you for contributing! 🙌**
