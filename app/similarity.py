from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Tuple
import threading

# Thread-safe cache for job vectors and vectorizer
_fitted_vectorizer = None
_job_vectors_cache = None
_cached_job_descriptions = None
_cache_lock = threading.Lock()


def compute_similarity_with_cache(
    resume_text: str,
    jobs: List[Tuple[int, str]]
) -> List[Tuple[int, float]]:
    """
    Compute similarity with caching for job vectors.
    The vectorizer is fitted on all job descriptions and cached.
    When new jobs are added, the cache is cleared and recomputed.
    
    Args:
        resume_text: The resume text to match
        jobs: List of tuples (job_id, job_description)
        
    Returns:
        List of tuples (job_id, similarity_score) sorted by score descending
    """
    if not jobs:
        return []
    
    global _fitted_vectorizer, _job_vectors_cache, _cached_job_descriptions
    
    # Extract job descriptions and IDs
    job_descriptions = [desc for _, desc in jobs]
    job_ids = [job_id for job_id, _ in jobs]
    
    with _cache_lock:
        # Check if cache is valid (same job descriptions)
        current_descriptions = tuple(job_descriptions)
        
        if (_fitted_vectorizer is None or 
            _job_vectors_cache is None or 
            _cached_job_descriptions != current_descriptions):
            
            # Create and fit vectorizer on all job descriptions
            _fitted_vectorizer = TfidfVectorizer(
                max_features=5000,
                stop_words='english',
                ngram_range=(1, 2),
                min_df=1
            )
            
            # Fit and transform job descriptions
            _job_vectors_cache = _fitted_vectorizer.fit_transform(job_descriptions)
            _cached_job_descriptions = current_descriptions
    
    # Transform resume using the fitted vectorizer
    resume_vector = _fitted_vectorizer.transform([resume_text])
    
    # Compute cosine similarity
    similarities = cosine_similarity(resume_vector, _job_vectors_cache)[0]
    
    # Create list of (job_id, score) tuples and sort by score descending
    results = [(job_ids[idx], float(score)) for idx, score in enumerate(similarities)]
    results.sort(key=lambda x: x[1], reverse=True)
    
    return results


def clear_cache():
    """Clear the job vectors cache"""
    global _fitted_vectorizer, _job_vectors_cache, _cached_job_descriptions
    with _cache_lock:
        _fitted_vectorizer = None
        _job_vectors_cache = None
        _cached_job_descriptions = None

