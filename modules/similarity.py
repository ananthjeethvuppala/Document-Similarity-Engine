from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(vectors):
    similarity = cosine_similarity(vectors[0], vectors[1])
    percent_similarity = similarity[0][0] * 100
    return percent_similarity