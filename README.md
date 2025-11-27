# Candidate-Job Matching Service

A FastAPI-based backend service that matches candidate resumes with job postings using TF-IDF vectorization and cosine similarity.

## Features

- **Job Management**: Create and retrieve job postings
- **Resume Management**: Upload and store candidate resumes
- **Intelligent Matching**: Find top-3 best matching jobs for any resume using TF-IDF and cosine similarity
- **Performance Optimization**: Cached TF-IDF vectors for jobs to improve response times

## Technical Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **ML/NLP**: scikit-learn (TfidfVectorizer, cosine_similarity)
- **Python**: 3.8+

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- PostgreSQL database server
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**:
   ```bash
   # Create database
   createdb job_matching
   
   # Or using psql:
   psql -U postgres
   CREATE DATABASE job_matching;
   ```

5. **Configure database connection**:
   - Copy `.env.example` to `.env`
   - Update `DATABASE_URL` in `.env` with your PostgreSQL credentials:
     ```
     DATABASE_URL=postgresql://username:password@localhost:5432/job_matching
     ```

6. **Initialize database tables**:
   The tables will be created automatically when you start the application for the first time.

### Running the Server

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## API Endpoints

### Jobs

#### Create a Job
```bash
POST /jobs
Content-Type: application/json

{
  "title": "Software Engineer",
  "description": "We are looking for a software engineer with experience in Python and FastAPI..."
}
```

#### Get All Jobs
```bash
GET /jobs
```

### Resumes

#### Create a Resume
```bash
POST /resumes
Content-Type: application/json

{
  "candidate_name": "John Doe",
  "text": "Experienced software developer with 5 years in Python, FastAPI, and machine learning..."
}
```

### Matches

#### Get Top-3 Job Matches for a Resume
```bash
GET /matches/{resume_id}
```

Response:
```json
[
  {
    "job_id": 1,
    "title": "Software Engineer",
    "score": 0.8542
  },
  {
    "job_id": 3,
    "title": "Backend Developer",
    "score": 0.7234
  },
  {
    "job_id": 2,
    "title": "Python Developer",
    "score": 0.6891
  }
]
```

## Example Usage

### Using cURL

1. **Create a job**:
   ```bash
   curl -X POST "http://localhost:8000/jobs" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Senior Python Developer",
       "description": "We need an experienced Python developer with knowledge of FastAPI, PostgreSQL, and machine learning. Experience with NLP and text similarity is a plus."
     }'
   ```

2. **Create another job**:
   ```bash
   curl -X POST "http://localhost:8000/jobs" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Data Scientist",
       "description": "Looking for a data scientist with experience in scikit-learn, NLP, and recommendation systems."
     }'
   ```

3. **Get all jobs**:
   ```bash
   curl -X GET "http://localhost:8000/jobs"
   ```

4. **Create a resume**:
   ```bash
   curl -X POST "http://localhost:8000/resumes" \
     -H "Content-Type: application/json" \
     -d '{
       "candidate_name": "Jane Smith",
       "text": "I am a Python developer with 7 years of experience. I have worked extensively with FastAPI, PostgreSQL, and scikit-learn. I have implemented several NLP projects including text similarity and recommendation systems."
     }'
   ```

5. **Get matches for resume (assuming resume_id=1)**:
   ```bash
   curl -X GET "http://localhost:8000/matches/1"
   ```

### Using Python requests

```python
import requests

BASE_URL = "http://localhost:8000"

# Create a job
job_response = requests.post(
    f"{BASE_URL}/jobs",
    json={
        "title": "Machine Learning Engineer",
        "description": "Seeking ML engineer with NLP and text processing experience."
    }
)
job_id = job_response.json()["id"]

# Create a resume
resume_response = requests.post(
    f"{BASE_URL}/resumes",
    json={
        "candidate_name": "Alice Johnson",
        "text": "ML engineer specializing in NLP, text similarity, and recommendation systems."
    }
)
resume_id = resume_response.json()["id"]

# Get matches
matches = requests.get(f"{BASE_URL}/matches/{resume_id}")
print(matches.json())
```

## Implementation Details

### Similarity Computation

- **TF-IDF Vectorization**: Uses scikit-learn's `TfidfVectorizer` with:
  - English stop words removal
  - 1-2 gram range
  - Maximum 5000 features
- **Cosine Similarity**: Computed between resume TF-IDF vector and all job description vectors
- **Caching**: Job TF-IDF vectors are cached in memory to avoid recomputation on subsequent match requests

### Database Schema

- **jobs**: `id` (PK), `title`, `description`
- **resumes**: `id` (PK), `candidate_name`, `text`

### Assumptions

1. **Text Preprocessing**: The TF-IDF vectorizer handles basic preprocessing (lowercasing, tokenization, stop word removal)
2. **Similarity Metric**: Cosine similarity is used as it's standard for text similarity with TF-IDF vectors
3. **Top-K Results**: Returns exactly top-3 matches (or fewer if less than 3 jobs exist)
4. **Caching Strategy**: Job vectors are cached in-memory. Cache is cleared when new jobs are added
5. **Concurrent Requests**: Thread-safe caching is implemented for concurrent API requests

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database connection and session management
│   ├── models.py             # SQLAlchemy models
│   ├── schemas.py            # Pydantic schemas for request/response
│   ├── similarity.py         # TF-IDF and similarity computation logic
│   └── routers/
│       ├── __init__.py
│       ├── jobs.py           # Job endpoints
│       ├── resumes.py        # Resume endpoints
│       └── matches.py        # Matching endpoints
├── requirements.txt
├── .env.example
└── README.md
```

## Development

### Running Tests

To run unit tests (if implemented):
```bash
pytest
```

### Database Migrations

For production, consider using Alembic for database migrations:
```bash
pip install alembic
alembic init alembic
```

## License

This project is provided as-is for demonstration purposes.

