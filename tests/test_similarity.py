import pytest
from app.similarity import compute_similarity_with_cache, clear_cache


def test_similarity_basic():
    """Test basic similarity computation"""
    clear_cache()
    
    resume_text = "Python developer with experience in FastAPI and machine learning"
    
    jobs = [
        (1, "We are looking for a Python developer with FastAPI experience"),
        (2, "Java developer position with Spring framework"),
        (3, "Machine learning engineer with NLP expertise")
    ]
    
    results = compute_similarity_with_cache(resume_text, jobs)
    
    # Should return 3 results
    assert len(results) == 3
    
    # Results should be sorted by score descending
    scores = [score for _, score in results]
    assert scores == sorted(scores, reverse=True)
    
    # First result should be job 1 (most similar - Python + FastAPI)
    assert results[0][0] == 1
    assert results[0][1] > 0.3  # Should have reasonable similarity
    
    # Scores should be between 0 and 1
    for _, score in results:
        assert 0 <= score <= 1


def test_similarity_empty_jobs():
    """Test similarity with empty job list"""
    clear_cache()
    
    resume_text = "Some resume text"
    results = compute_similarity_with_cache(resume_text, [])
    
    assert results == []


def test_similarity_exact_match():
    """Test similarity with exact text match"""
    clear_cache()
    
    text = "Python developer with FastAPI"
    
    jobs = [
        (1, "Python developer with FastAPI"),
        (2, "Java developer"),
    ]
    
    results = compute_similarity_with_cache(text, jobs)
    
    # First result should be the exact match
    assert results[0][0] == 1
    assert results[0][1] > 0.9  # Very high similarity for exact match


def test_similarity_caching():
    """Test that caching works correctly"""
    clear_cache()
    
    resume_text = "Data scientist"
    jobs = [
        (1, "Machine learning engineer"),
        (2, "Data scientist position"),
    ]
    
    # First call
    results1 = compute_similarity_with_cache(resume_text, jobs)
    
    # Second call with same jobs (should use cache)
    results2 = compute_similarity_with_cache(resume_text, jobs)
    
    # Results should be identical
    assert results1 == results2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

