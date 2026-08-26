import re
from typing import Dict, List, Any
import pdfplumber
from pathlib import Path


SKILLS_DATABASE = {
    # Languages
    "python", "javascript", "java", "cpp", "csharp", "go", "rust", "php", "ruby", "kotlin",
    "swift", "scala", "r", "matlab", "sql", "typescript", "c", "c++", "c#", "bash",
    
    # Web/Frontend
    "react", "vue", "angular", "svelte", "html", "css", "tailwind", "bootstrap",
    "nextjs", "next.js", "nuxt", "django", "flask", "fastapi", "express",
    
    # Backend/Data
    "nodejs", "node.js", "mongodb", "postgresql", "mysql", "redis", "elasticsearch",
    "graphql", "rest", "grpc", "kafka", "rabbitmq", "docker", "kubernetes",
    
    # Data Science/ML
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras", "mlflow",
    "matplotlib", "seaborn", "plotly", "spark", "airflow", "dbt",
    
    # Cloud
    "aws", "azure", "gcp", "heroku", "vercel", "netlify", "cloudflare",
    
    # DevOps/Tools
    "git", "github", "gitlab", "bitbucket", "ci/cd", "jenkins", "circleci",
    "terraform", "ansible", "prometheus", "grafana", "datadog", "newrelic",
    
    # Other
    "linux", "macos", "windows", "figma", "jira", "slack", "notion",
    "agile", "scrum", "kanban", "testing", "api", "microservices",
}


class ResumeExtractor:
    def __init__(self):
        self.skills_db = SKILLS_DATABASE
        
    def extract_text(self, file_path: str) -> str:
        """Extract text from PDF or TXT file."""
        path = Path(file_path)
        
        if path.suffix.lower() == ".pdf":
            return self._extract_from_pdf(file_path)
        elif path.suffix.lower() == ".txt":
            return self._extract_from_txt(file_path)
        else:
            raise ValueError(f"Unsupported file type: {path.suffix}")
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF using pdfplumber."""
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text
    
    def _extract_from_txt(self, file_path: str) -> str:
        """Extract text from TXT file."""
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    
    def extract_email(self, text: str) -> str:
        """Extract email address from text."""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(pattern, text)
        return match.group(0) if match else None
    
    def extract_phone(self, text: str) -> str:
        """Extract phone number from text."""
        patterns = [
            r'\+?1?\s*\(?(\d{3})\)?[\s.-]?(\d{3})[\s.-]?(\d{4})',  # US format
            r'\+\d{1,3}\s?\d{1,14}',  # International
            r'\(?0\d{3,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}',  # UK format
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        return None
    
    def extract_name(self, text: str) -> str:
        """Extract name from text (first non-email line with 2+ capitalized words)."""
        lines = text.split('\n')
        for line in lines[:10]:  # Check first 10 lines
            line = line.strip()
            if not line or '@' in line or len(line) > 100:
                continue
            words = line.split()
            if len(words) >= 2:
                # Check if at least 2 words start with capital
                cap_words = sum(1 for w in words if w and w[0].isupper())
                if cap_words >= 2:
                    return line
        return None
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from text by matching against skills database."""
        text_lower = text.lower()
        found_skills = set()
        
        for skill in self.skills_db:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(skill)
        
        return sorted(list(found_skills))
    
    def extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience (company, role, duration)."""
        experience = []
        
        # Pattern: look for lines with common job titles
        job_titles = [
            "engineer", "developer", "analyst", "manager", "lead", "architect",
            "scientist", "associate", "consultant", "intern", "specialist"
        ]
        
        lines = text.split('\n')
        current_exp = {}
        
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            
            # Detect role
            for title in job_titles:
                if title in line_lower and len(line) < 100:
                    if current_exp:
                        experience.append(current_exp)
                    current_exp = {"role": line.strip(), "company": "", "duration": ""}
                    break
            
            # Detect company (usually before role or after)
            if current_exp and not current_exp.get("company"):
                if any(indicator in line_lower for indicator in ["at ", "- ", "•"]):
                    current_exp["company"] = line.strip()
            
            # Detect dates
            if current_exp and not current_exp.get("duration"):
                date_pattern = r'(\d{4}|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|Present|Current)'
                if re.search(date_pattern, line):
                    current_exp["duration"] = line.strip()
        
        if current_exp:
            experience.append(current_exp)
        
        # Filter out empty entries
        return [exp for exp in experience if exp.get("role")]
    
    def extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education (degree, institution, year)."""
        education = []
        degrees = ["bachelor", "master", "phd", "diploma", "associate", "b.tech", "m.tech", "b.s.", "m.s."]
        
        lines = text.split('\n')
        current_edu = {}
        
        for line in lines:
            line_lower = line.lower().strip()
            
            # Detect degree
            for degree in degrees:
                if degree in line_lower:
                    if current_edu:
                        education.append(current_edu)
                    current_edu = {"degree": line.strip(), "institution": "", "year": ""}
                    break
            
            # Detect university/institution
            if current_edu and not current_edu.get("institution"):
                if any(keyword in line_lower for keyword in ["university", "institute", "college", "school"]):
                    current_edu["institution"] = line.strip()
            
            # Detect graduation year
            if current_edu and not current_edu.get("year"):
                year_match = re.search(r'\b(20\d{2}|19\d{2})\b', line)
                if year_match:
                    current_edu["year"] = year_match.group(1)
        
        if current_edu:
            education.append(current_edu)
        
        return [edu for edu in education if edu.get("degree")]
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Main parsing method - extracts all information and returns structured JSON."""
        text = self.extract_text(file_path)
        
        result = {
            "name": self.extract_name(text),
            "email": self.extract_email(text),
            "phone": self.extract_phone(text),
            "skills": self.extract_skills(text),
            "experience": self.extract_experience(text),
            "education": self.extract_education(text),
        }
        
        return result
