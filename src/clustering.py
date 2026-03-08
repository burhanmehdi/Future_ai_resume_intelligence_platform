
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans

model=SentenceTransformer('all-MiniLM-L6-v2')

def cluster_resumes(resumes,k=3):
    emb=model.encode(resumes)
    km=KMeans(n_clusters=k,random_state=42)
    labels=km.fit_predict(emb)
    return labels
