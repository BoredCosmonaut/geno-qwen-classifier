import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer,AutoModelForCausalLM
import torch

DATA_FILE = "data/genes.json"
INDEX_FILE = "data/data_gene_index.faiss"

EMBED_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "microsoft/phi-3-mini-4k-instruct"


TOP_K = 5 

embedder = SentenceTransformer(EMBED_MODEL)

tokenizer = AutoTokenizer.from_pretrained(LLM_MODEL)
llm = AutoModelForCausalLM.from_pretrained(
    LLM_MODEL,
    dtype = torch.float16,
    device_map = "cuda"
)

print("Model device:", next(llm.parameters()).device)

def retrive_genes(query):
    index = faiss.read_index(INDEX_FILE)
    with open(DATA_FILE,"r",encoding = "UTF-8") as f:
        genes = json.load(f)
    query_embedding = embedder.encode([query]).astype("float32")
    distances , indices = index.search(query_embedding,TOP_K)

    retrived = [genes[i] for i in indices[0]]
    return retrived

def build_prompt(query, genes):
    context = "\n".join(
        f"- {g['symbol']}: {g['description']}" for g in genes
    )

    prompt = f"""
You are a biomedical research assistant.

Question:
{query}

Relevant genes:
{context}

Explain why these genes are relevant. Be concise and scientific.
"""
    return prompt.strip()


def explain(query):
    genes= retrive_genes(query)
    prompt = build_prompt(query,genes)

    inputs = tokenizer(prompt,return_tensors = "pt").to(llm.device)

    output = llm.generate(
        **inputs,
        max_new_tokens = 300,
        do_sample = False
    )

    response = tokenizer.decode(output[0],skip_special_tokens = True)

    print("\nExplain\n")
    print(response)
    print("\nRetrived Genes\n")
    for g in genes:
        print(f"{g['symbol']} — {g['description']}")


if __name__ == "__main__":
    explain("Why are these genes important for DNA repair?")