
import gzip
import json
import os

INPUT_FILE = "data/raw_gene_info.txt"
OUTPUT_FILE = "data/genes.json"


def parse_genes():
    genes = []

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"{INPUT_FILE} not found. Run download_genes.py first.")

    with gzip.open(INPUT_FILE, "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                continue

            fields = line.strip().split("\t")

            gene = {
                "gene_id": fields[1],
                "symbol": fields[2],
                "description": fields[8],
                "organism": fields[0],
            }

            genes.append(gene)

    print(f"Parsed {len(genes)} genes")

    os.makedirs("data", exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(genes, f, indent=2)


if __name__ == "__main__":
    parse_genes()
