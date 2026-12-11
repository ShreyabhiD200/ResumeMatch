
import re

import fitz
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. Application setup
# --------------------------------------------------

app = FastAPI(
    title="ResumeMatch API",
    description="Analyze resume compatibility with a job description.",
    version="1.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB
MAX_JOB_DESCRIPTION_LENGTH = 30000


# --------------------------------------------------
# 2. Skill dictionary
# --------------------------------------------------

SKILL_PATTERNS = {

    # Programming languages
    "Python": r"\bpython\b",
    "Java": r"\bjava\b",
    "JavaScript": r"javascript|ecmascript|\bjs\b",
    "TypeScript": r"\btypescript\b",
    "C++": r"\bc\+\+\b",
    "C#": r"\bc#\b",
    "SQL": r"\bsql\b",
    "R Programming": r"\br programming\b|\blanguage r\b",

    # Web development
    "HTML": r"\bhtml5?\b",
    "CSS": r"\bcss3?\b",
    "React": r"\breact(?:\.js)?\b",
    "Angular": r"\bangular\b",
    "Vue": r"\bvue(?:\.js)?\b",
    "Node.js": r"\bnode(?:\.js)?\b",
    "Express": r"\bexpress(?:\.js)?\b",
    "Next.js": r"\bnext\.js\b",
    "FastAPI": r"\bfastapi\b",
    "Django": r"\bdjango\b",
    "Flask": r"\bflask\b",
    "REST API": r"\brest(?:ful)?\s+apis?\b",
    "GraphQL": r"\bgraphql\b",
    "Bootstrap": r"\bbootstrap\b",
    "Tailwind CSS": r"\btailwind(?:\s+css)?\b",

    # Databases
    "DBMS": r"\bdbms\b|database management systems?",
    "Relational Databases": r"\brdbms\b|relational databases?",
    "MySQL": r"\bmysql\b",
    "PostgreSQL": r"\bpostgresql\b|\bpostgres\b",
    "MongoDB": r"\bmongodb\b",
    "Redis": r"\bredis\b",
    "Oracle Database": r"\boracle database\b",

    # Data structures and computer science
    "DSA": r"\bdsa\b|data structures\s*(?:and|&)\s*algorithms",
    "Data Structures": r"data\s+structures",
    "Algorithms": r"algorithms?",
    "OOP": r"\boop\b|object[- ]oriented programming",
    "Operating Systems": r"operating systems?",
    "Computer Networks": r"computer networks?",
    "Software Engineering": r"software engineering",
    "System Design": r"system design",
    "Problem Solving": r"problem[- ]solving|problem solving skills",

    # Data science and machine learning
    "Pandas": r"\bpandas\b",
    "NumPy": r"\bnumpy\b",
    "Matplotlib": r"\bmatplotlib\b",
    "Seaborn": r"\bseaborn\b",
    "Scikit-learn": r"\bscikit[- ]learn\b|\bsklearn\b",
    "TensorFlow": r"\btensorflow\b",
    "PyTorch": r"\bpytorch\b",
    "Keras": r"\bkeras\b",
    "Machine Learning": r"machine learning",
    "Deep Learning": r"deep learning",
    "NLP": r"\bnlp\b|natural language processing",
    "Computer Vision": r"computer vision",
    "Generative AI": r"generative ai",
    "LLMs": r"\bllms?\b|large language models?",
    "Data Analysis": r"data analysis|data analytics",
    "Data Visualization": r"data visualization",
    "Statistics": r"\bstatistics\b",
    "Power BI": r"\bpower\s*bi\b",
    "Tableau": r"\btableau\b",
    "Excel": r"\bexcel\b",

    # Cloud and DevOps
    "Git": r"\bgit\b",
    "GitHub": r"\bgithub\b",
    "Docker": r"\bdocker\b",
    "Kubernetes": r"\bkubernetes\b",
    "CI/CD": r"\bci\s*/\s*cd\b|\bcontinuous integration\b|\bcontinuous deployment\b",
    "AWS": r"\baws\b|amazon web services",
    "Azure": r"\bazure\b",
    "Google Cloud": r"google cloud|gcp",
    "Linux": r"\blinux\b",
    "Jenkins": r"\bjenkins\b",
    "Terraform": r"\bterraform\b",
    "Postman": r"\bpostman\b",

    # Cybersecurity
    "Cybersecurity": r"cybersecurity|cyber security",
    "Network Security": r"network security",
    "Penetration Testing": r"penetration testing",
    "Ethical Hacking": r"ethical hacking",

    # Design
    "UI/UX": r"ui\s*/\s*ux|user interface|user experience",
    "Figma": r"\bfigma\b",
    "Adobe Photoshop": r"adobe photoshop|\bphotoshop\b",
    "Adobe Illustrator": r"adobe illustrator",
    "Wireframing": r"\bwireframing\b|\bwireframes?\b",
    "Prototyping": r"\bprototyping\b|\bprototypes?\b",

    # Business and management
    "Marketing": r"\bmarketing\b",
    "Digital Marketing": r"digital marketing",
    "SEO": r"\bseo\b|search engine optimization",
    "Content Writing": r"content writing",
    "Public Speaking": r"public speaking",
    "Project Management": r"project management",
    "Product Management": r"product management",
    "Business Analysis": r"business analysis",
    "Sales": r"\bsales\b",
    "Customer Service": r"customer service",
    "Social Media Management": r"social media management",

    # Soft skills
    "Communication": r"\bcommunication\b",
    "Leadership": r"\bleadership\b",
    "Teamwork": r"\bteamwork\b",
    "Collaboration": r"\bcollaboration\b",
    "Critical Thinking": r"critical thinking",
    "Analytical Thinking": r"analytical thinking",
    "Time Management": r"time management",
    "Adaptability": r"\badaptability\b",
    "Creativity": r"\bcreativity\b",
    "Negotiation": r"\bnegotiation\b",
    "Stakeholder Management": r"stakeholder management",
    "Attention to Detail": r"attention to detail",
    "Decision Making": r"decision[- ]making",
    "Conflict Resolution": r"conflict resolution",
    "Interpersonal Skills": r"interpersonal skills",
    "Research": r"\bresearch\b",

    # Development methodologies
    "Agile": r"\bagile\b",
    "Scrum": r"\bscrum\b",
    "SDLC": r"\bsdlc\b|software development life cycle",
}


# --------------------------------------------------
# 3. Text preprocessing
# --------------------------------------------------

def preprocess_text(text: str) -> str:
    """
    Normalize text for document similarity comparison.
    """

    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# --------------------------------------------------
# 4. Resume text extraction
# --------------------------------------------------

def extract_resume_text(file_bytes: bytes) -> str:
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        document = fitz.open(
            stream=file_bytes,
            filetype="pdf"
        )

        if document.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Password-protected PDFs are not supported."
            )

        if len(document) > 50:
            raise HTTPException(
                status_code=400,
                detail="PDF contains too many pages. Maximum allowed is 50."
            )

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text() + "\n"

        document.close()

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF. Please upload a text-based PDF."
            )

        return extracted_text

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read the uploaded PDF."
        )


# --------------------------------------------------
# 5. Skill extraction
# --------------------------------------------------

def extract_skills(text: str) -> list:
    """
    Detect skills mentioned in the supplied text.
    """

    normalized_text = text.lower()
    found_skills = []

    for skill, pattern in SKILL_PATTERNS.items():

        regex = rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])"

        if re.search(regex, normalized_text, re.IGNORECASE):
            found_skills.append(skill)

    # Recognize DSA when both concepts are separately mentioned.
    if (
        "Data Structures" in found_skills
        and "Algorithms" in found_skills
        and "DSA" not in found_skills
    ):
        found_skills.append("DSA")

    return found_skills


# --------------------------------------------------
# 6. Required and preferred skill classification
# --------------------------------------------------

PREFERRED_CUES = [
    "preferred",
    "preferably",
    "nice to have",
    "good to have",
    "bonus",
    "desirable",
    "a plus",
    "optional"
]

REQUIRED_CUES = [
    "required",
    "mandatory",
    "must have",
    "must-have",
    "essential",
    "minimum qualification",
    "minimum requirement"
]


def classify_skill_requirement(text: str, skill: str) -> str:
    """
    Classify a job skill as required, preferred, or unspecified.

    This uses nearby keywords and is a heuristic, not a full
    natural-language understanding system.
    """

    pattern = SKILL_PATTERNS[skill]

    matches = list(
        re.finditer(pattern, text, re.IGNORECASE)
    )

    classifications = []

    for match in matches:

        start = max(0, match.start() - 120)
        end = min(len(text), match.end() + 120)

        context = text[start:end].lower()

        has_preferred_cue = any(
            cue in context for cue in PREFERRED_CUES
        )

        has_required_cue = any(
            cue in context for cue in REQUIRED_CUES
        )

        if has_preferred_cue:
            classifications.append("preferred")

        elif has_required_cue:
            classifications.append("required")

        else:
            classifications.append("unspecified")

    # If a skill is mentioned more than once, required takes priority.
    if "required" in classifications:
        return "required"

    if "preferred" in classifications:
        return "preferred"

    return "unspecified"


def classify_job_skills(
    job_description: str,
    job_skills: list
) -> dict:
    """
    Divide detected job skills into requirement categories.
    """

    required_skills = []
    preferred_skills = []
    unspecified_skills = []

    for skill in job_skills:

        classification = classify_skill_requirement(
            job_description,
            skill
        )

        if classification == "required":
            required_skills.append(skill)

        elif classification == "preferred":
            preferred_skills.append(skill)

        else:
            unspecified_skills.append(skill)

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "unspecified_job_skills": unspecified_skills
    }


# --------------------------------------------------
# 7. Resume and job description similarity
# --------------------------------------------------

def calculate_match_score(
    resume_text: str,
    job_text: str
) -> float:
    """
    Calculate document-level TF-IDF cosine similarity.

    This score measures textual similarity, not hiring probability.
    """

    resume_text = preprocess_text(resume_text)
    job_text = preprocess_text(job_text)

    if not resume_text or not job_text:
        return 0.0

    vectorizer = TfidfVectorizer()

    try:
        tfidf_matrix = vectorizer.fit_transform([
            resume_text,
            job_text
        ])

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        return round(float(similarity) * 100, 2)

    except ValueError:
        return 0.0


# --------------------------------------------------
# 8. Skill coverage calculation
# --------------------------------------------------

def calculate_skill_coverage(
    matched_skills: list,
    job_skills: list
) -> float:
    """
    Calculate the percentage of detected job-description
    skills that are also detected in the resume.
    """

    if not job_skills:
        return 0.0

    coverage = (
        len(matched_skills) / len(job_skills)
    ) * 100

    return round(coverage, 2)


# --------------------------------------------------
# 9. Recommendation generation
# --------------------------------------------------

def generate_recommendations(
    matched_skills: list,
    missing_skills: list,
    match_score: float
) -> list:
    """
    Generate basic recommendations based on analysis results.
    """

    recommendations = []

    if missing_skills:

        missing_text = ", ".join(missing_skills)

        recommendations.append(
            f"The following job-description skills were not detected "
            f"in your resume: {missing_text}. Check whether you have "
            f"relevant experience with them and, if so, describe it "
            f"accurately in your resume."
        )

    if matched_skills:

        recommendations.append(
            "Consider highlighting your matching skills through "
            "relevant projects, work experience, and achievements."
        )

    if match_score < 30:

        recommendations.append(
            "The textual similarity between the documents is low. "
            "Review whether your relevant experience and projects "
            "are clearly described using accurate, job-relevant language."
        )

    elif match_score < 60:

        recommendations.append(
            "There is some textual overlap between your resume and "
            "the job description. Consider improving the descriptions "
            "of relevant skills and experiences."
        )

    else:

        recommendations.append(
            "Your resume has substantial textual overlap with the "
            "job description. Ensure that your listed skills and "
            "experiences are supported by actual examples."
        )

    if not recommendations:

        recommendations.append(
            "Add relevant skills, projects, and experience to your "
            "resume to make the analysis more informative."
        )

    return recommendations


# --------------------------------------------------
# 10. Health check endpoint
# --------------------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "ResumeMatch API is running."
    }


# --------------------------------------------------
# 11. Resume analysis endpoint
# --------------------------------------------------

@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Validate file extension
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # Read uploaded file
    file_bytes = await resume.read()

    # Validate file size
    if len(file_bytes) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=400,
            detail="File size exceeds the 5 MB limit."
        )

    # Validate PDF signature
    if not file_bytes.startswith(b"%PDF-"):

        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    # Validate job description
    if not job_description or not job_description.strip():

        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    if len(job_description) > MAX_JOB_DESCRIPTION_LENGTH:

        raise HTTPException(
            status_code=400,
            detail="Job description exceeds the 30,000 character limit."
        )

    # Extract resume text
    resume_text = extract_resume_text(file_bytes)

    # Extract skills from both documents
    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    # Find matching and missing skills
    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate scores
    match_score = calculate_match_score(
        resume_text,
        job_description
    )

    skill_coverage = calculate_skill_coverage(
        matched_skills,
        job_skills
    )

    # Classify job requirements
    skill_classification = classify_job_skills(
        job_description,
        job_skills
    )

    # Generate recommendations
    recommendations = generate_recommendations(
        matched_skills,
        missing_skills,
        match_score
    )

    # Return analysis results
    return {
        "match_score": match_score,
        "skill_coverage": skill_coverage,

        "matched_skills": matched_skills,
        "missing_skills": missing_skills,

        "resume_skills": resume_skills,
        "job_skills": job_skills,

        "required_skills": skill_classification[
            "required_skills"
        ],

        "preferred_skills": skill_classification[
            "preferred_skills"
        ],

        "unspecified_job_skills": skill_classification[
            "unspecified_job_skills"
        ],

        "recommendations": recommendations
    }
