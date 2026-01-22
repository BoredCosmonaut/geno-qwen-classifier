import  json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

DATA_FILE = 'data/genes.json'
INDEX_FILE = 'data_gene_index.faiss'

model = SentenceTransformer('all-MiniLM-L6-v2')

def build_index():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        genes = json.load(f)
    
    texts = [
        f"{g['symbol']}:{g['description']}"
        for g in genes
        if g['description']
    ]

    embeddings = model.encode(texts,show_progress_bar = True)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    faiss.write_index(index,INDEX_FILE)

    print('FAISS index done')

if __name__ == '__main__':
    build_index()