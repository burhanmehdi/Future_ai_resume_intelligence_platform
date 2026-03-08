
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_scores(resumes,job):
    emb=model.encode(resumes+[job])
    r=emb[:-1]
    j=emb[-1]
    return cosine_similarity(r,[j])
