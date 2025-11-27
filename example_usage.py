#!/usr/bin/env python3
"""
Example script demonstrating API usage for the Candidate-Job Matching Service.
Run this after starting the FastAPI server.
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"


def print_response(title, response):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(json.dumps(response, indent=2))


def main():
    print("Candidate-Job Matching Service - Example Usage")
    print("=" * 60)
    
    # 1. Create jobs
    print("\n1. Creating job postings...")
    
    jobs_data = [
        {
            "title": "Senior Python Developer",
            "description": "We are looking for an experienced Python developer with strong knowledge of FastAPI, PostgreSQL, and RESTful API design. Experience with machine learning and NLP is a plus."
        },
        {
            "title": "Data Scientist",
            "description": "Seeking a data scientist with expertise in scikit-learn, natural language processing, and recommendation systems. Must have experience with text similarity algorithms."
        },
        {
            "title": "Backend Engineer",
            "description": "Backend engineer position requiring experience with Python, database design, and API development. Knowledge of microservices architecture preferred."
        },
        {
            "title": "Machine Learning Engineer",
            "description": "ML engineer role focusing on NLP, text processing, and similarity matching. Experience with TF-IDF, cosine similarity, and vectorization required."
        }
    ]
    
    created_jobs = []
    for job_data in jobs_data:
        response = requests.post(f"{BASE_URL}/jobs", json=job_data)
        if response.status_code == 201:
            job = response.json()
            created_jobs.append(job)
            print(f"   ✓ Created job: {job['title']} (ID: {job['id']})")
        else:
            print(f"   ✗ Failed to create job: {response.text}")
    
    # 2. Get all jobs
    print("\n2. Retrieving all jobs...")
    response = requests.get(f"{BASE_URL}/jobs")
    if response.status_code == 200:
        jobs = response.json()
        print(f"   ✓ Found {len(jobs)} jobs")
        for job in jobs:
            print(f"      - {job['title']} (ID: {job['id']})")
    
    # 3. Create resumes
    print("\n3. Creating candidate resumes...")
    
    resumes_data = [
        {
            "candidate_name": "Alice Johnson",
            "text": "Experienced Python developer with 7 years of experience. Strong background in FastAPI, PostgreSQL, and RESTful API development. Have worked on several NLP projects involving text similarity and recommendation systems. Proficient in scikit-learn and machine learning."
        },
        {
            "candidate_name": "Bob Smith",
            "text": "Data scientist specializing in natural language processing and text analysis. Expert in TF-IDF vectorization, cosine similarity, and recommendation algorithms. Experience with scikit-learn and building matching systems."
        },
        {
            "candidate_name": "Carol Williams",
            "text": "Backend engineer with experience in Java and Spring framework. Looking to transition to Python development. Have worked on database design and microservices."
        }
    ]
    
    created_resumes = []
    for resume_data in resumes_data:
        response = requests.post(f"{BASE_URL}/resumes", json=resume_data)
        if response.status_code == 201:
            resume = response.json()
            created_resumes.append(resume)
            print(f"   ✓ Created resume for: {resume['candidate_name']} (ID: {resume['id']})")
        else:
            print(f"   ✗ Failed to create resume: {response.text}")
    
    # 4. Get matches for each resume
    print("\n4. Finding top-3 job matches for each resume...")
    
    for resume in created_resumes:
        print(f"\n   Matching jobs for {resume['candidate_name']} (Resume ID: {resume['id']})...")
        response = requests.get(f"{BASE_URL}/matches/{resume['id']}")
        
        if response.status_code == 200:
            matches = response.json()
            print(f"   Top {len(matches)} matches:")
            for i, match in enumerate(matches, 1):
                print(f"      {i}. {match['title']} (Job ID: {match['job_id']}) - Score: {match['score']:.4f}")
        else:
            print(f"   ✗ Failed to get matches: {response.text}")
    
    # 5. Test with non-existent resume
    print("\n5. Testing error handling...")
    response = requests.get(f"{BASE_URL}/matches/99999")
    if response.status_code == 404:
        print("   ✓ Correctly returned 404 for non-existent resume")
    else:
        print(f"   ✗ Unexpected response: {response.status_code}")
    
    print("\n" + "=" * 60)
    print("Example usage completed!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        # Check if server is running
        response = requests.get(f"{BASE_URL}/")
        if response.status_code != 200:
            print("Error: Server is not responding. Please start the server first:")
            print("  uvicorn app.main:app --reload")
            exit(1)
    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to server. Please start the server first:")
        print("  uvicorn app.main:app --reload")
        exit(1)
    
    main()

