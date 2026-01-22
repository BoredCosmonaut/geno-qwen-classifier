import requests
import json
from tqdm import tqdm

NBCI_SUMMARY_URL = (
    "https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/"
    "Homo_sapiens.gene_info.gz"
)

OUTPUT_FILE = "data/raw_gene_info.txt"


def download_gene_file():
    print('Downloading Gene Data')
    r = requests.get(NBCI_SUMMARY_URL, stream= True)
    r.raise_for_status()

    with open(OUTPUT_FILE,'wb') as f:
        for chunk in tqdm(r.iter_content(chunk_size=8192)):
            f.write(chunk)
    print('Download complete')

if __name__ == '__main__':
    download_gene_file()