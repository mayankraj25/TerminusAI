import faiss
import pickle
import numpy as np
from vectorstore.embedder import get_embeddings

FAISS_INDEX="vectorstore/faiss.index"
META_FILES="vectorstore/meta.pkl"

def search_logs(query: str, k:int =5)->list[dict]:
    index= faiss.read_index(FAISS_INDEX)
    with open(META_FILES,'rb') as f:
        matadata=pickle.load(f)
    
    query_vector=get_embeddings([query])[0]
    D,I=index.search(np.array([query_vector], dtype=np.float32), k)

    results = [metadata[i] for i in I[0] if i< len(metadata)]
    return results