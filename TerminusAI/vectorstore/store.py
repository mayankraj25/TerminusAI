import os
import faiss
import pickle
import numpy as np
from vectorstore.embedder import get_embeddings

FAIS_INDEX=vectorstore/faiss.index
META_FILES=vectorstore/meta.pkl

def store_logs(logs: list[dict]):
    texts=[log[message] for log in logs]
    embeddings=get_embeddings(texts)

    dim=len(embeddings[0])
    index=faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings,dtype=np.float32))
    faiss.write_index(index,FAIS_INDEX)

    with open(META_FILES,'wb') as f:
        pickle.dump(logs,f)


