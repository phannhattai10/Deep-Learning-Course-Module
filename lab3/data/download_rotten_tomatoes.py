"""Tải và kiểm tra ba tập Rotten Tomatoes theo phiên bản cố định trên Hugging Face."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parent / "rotten_tomatoes"
REVISION = "aa13bc287fa6fcab6daf52f0dfb9994269ffea28"
BASE = f"https://huggingface.co/datasets/cornell-movie-review-data/rotten_tomatoes/resolve/{REVISION}"
FILES = {
    "train": (8530, "f899e3cb8124a12b7d82c30ba5cd35d27eb6575d1b10d65f731a60348454a959"),
    "validation": (1066, "3ea894e394cd24413b781790683924a2598507d146da9b4ad0a2a01830c77b00"),
    "test": (1066, "5427a2b59d1b9bed1ea5cc3f963843bd13ea7443f32d27e74a957a3d181cc545"),
}


def main():
    ROOT.mkdir(exist_ok=True)
    for split, (size, digest) in FILES.items():
        dest = ROOT / f"{split}.parquet"
        if not dest.exists():
            with urlopen(f"{BASE}/{dest.name}", timeout=90) as response:
                data = response.read()
            if sha256(data).hexdigest() != digest:
                raise ValueError(f"{split}: dữ liệu tải về không khớp SHA-256")
            dest.write_bytes(data)
        if sha256(dest.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Hãy kiểm tra tệp cục bộ có SHA-256 khác nguồn: {dest}")
        table = pq.read_table(dest, columns=["text", "label"])
        counts = Counter(table["label"].to_pylist())
        if table.num_rows != size or counts != {0: size // 2, 1: size // 2}:
            raise ValueError(f"{split}: số dòng hoặc phân bố nhãn không hợp lệ")
        if any(not text or not text.strip() for text in table["text"].to_pylist()):
            raise ValueError(f"{split}: có văn bản trống")
        print(f"{split}: {size} | negative={counts[0]} | positive={counts[1]}")


if __name__ == "__main__":
    main()
