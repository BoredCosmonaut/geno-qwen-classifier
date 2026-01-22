import json
import faiss
import numpy as np
from sentence_transformers import  SentenceTransformer

DATA_FILE = "data/genes.json"
INDEX_FILE = "data/data_gene_index.faiss"

model = SentenceTransformer("all-MiniLM-L6-v2")

def query(text, k=5):
    with open(DATA_FILE,'r',encoding='utf-8') as f:
        genes = json.load(f)
    
    index = faiss.read_index(INDEX_FILE)

    q_emb = model.encode([text]).astype('float32')
    distances,indices = index.search(q_emb,k)

    for idx in indices[0]:
        g = genes[idx]
        print(f"\n{g['symbol']}")
        print(g["description"])

if __name__ == '__main__':
    query("genes involved in DNA repair")