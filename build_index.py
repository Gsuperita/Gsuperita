"""Reshape ACS Table S8 into a searchable gene index. Python 3 + openpyxl."""
import csv
import sys
from pathlib import Path
from openpyxl import load_workbook


def build(source):
    book = load_workbook(source, read_only=True, data_only=True)
    try:
        rows = book["Table S8"].values
        next(rows)
        headers = next(rows)[:4]
        if headers != ("metadata_A-OS", "metadata_B-OS", "Dataset1_A-OS", "Dataset1_B-OS"):
            raise ValueError("Unexpected S8 header")
        index = {}
        for number, row in enumerate(rows, 3):
            for name, gene in zip(headers, row):
                if gene:
                    index.setdefault(gene, []).append((name, number))
    finally:
        book.close()
    with Path("hub-genes.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene", "source_column", "source_row"])
        for gene in sorted(index):
            for name, number in index[gene]:
                writer.writerow([gene, name, number])


if __name__ == "__main__":
    build(sys.argv[1])
