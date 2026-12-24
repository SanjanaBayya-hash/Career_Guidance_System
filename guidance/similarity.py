from sklearn.metrics.pairwise import cosine_similarity
def rank(query_vector,career_matrix):return cosine_similarity(query_vector,career_matrix).ravel()
