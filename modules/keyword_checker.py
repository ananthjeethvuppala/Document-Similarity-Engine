def find_missing_keywords(resume_text, job_text):

    resume_words = set(resume_text.split())
    job_words = set(job_text.split())
    
    missing_keywords = job_words - resume_words
    
    return sorted(missing_keywords)