"""Tải và kiểm tra hai nguồn văn bản cho Lab 5. Dùng lại tệp có sẵn."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parent
CHAR_URL = (
    "https://raw.githubusercontent.com/karpathy/char-rnn/"
    "6f9487a6fe5b420b7ca9afb0d7c078e37c1d1b4e/data/tinyshakespeare/input.txt"
)
NEWS_URL = (
    "https://huggingface.co/datasets/fancyzhx/ag_news/resolve/"
    "eb185aade064a813bc0b7f42de02595523103ca4/data"
)
NEWS = {
    "train": (30000, "fc508d6d9868594e3da960a8cfeb63ab5a4746598b93428c224397080c1f52ee"),
    "test": (1900, "71de87ec66bc5737752a2502204dfa6d7fe9856ade3ea444dc6317789a4f13fb"),
}


def fetch(relative, url, digest):
    path = ROOT / relative
    path.parent.mkdir(exist_ok=True)
    if path.exists():
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=120) as response:
            data = response.read()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 không khớp: {relative}")
    if not path.exists():
        path.write_bytes(data)
    return path


def main():
    corpus = fetch(
        "tinyshakespeare/input.txt", CHAR_URL,
        "86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed",
    ).read_text(encoding="utf-8")
    print(f"Tiny Shakespeare: {len(corpus):,} ký tự, {len(set(corpus))} ký tự phân biệt")

    for split, (per_class, digest) in NEWS.items():
        path = fetch(f"ag_news/{split}.parquet",
                     f"{NEWS_URL}/{split}-00000-of-00001.parquet", digest)
        table = pq.read_table(path, columns=["text", "label"])
        counts = Counter(table["label"].to_pylist())
        if counts != {k: per_class for k in range(4)}:
            raise ValueError(f"{split}: phân bố nhãn không đúng")
        if any(not s or not s.strip() for s in table["text"].to_pylist()):
            raise ValueError(f"{split}: có văn bản trống")
        print(f"AG News {split}: {table.num_rows:,} mẫu, {dict(counts)}")


if __name__ == "__main__":
    main()
