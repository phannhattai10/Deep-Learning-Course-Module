"""Tải đúng phiên bản trọng số và từ vựng cho hai bài, dùng lại khi ngoại tuyến."""

import hashlib
from pathlib import Path
from shutil import copyfileobj
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent / "models"
MODELS = {
    "tiny": (
        "google/bert_uncased_L-2_H-128_A-2",
        "30b0a37ccaaa32f332884b96992754e246e48c5f",
        "7fb69ad9f6866d8983183c930e33828f326470bf6ad8bbb2ad4ed957a92e9414",
        ["config.json", "vocab.txt", "model.safetensors"],
    ),
    "sentiment": (
        "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
        "714eb0fa89d2f80546fda750413ed43d93601a13",
        "7c3919835e442510166d267fe7cbe847e0c51cd26d9ba07b89a57b952b49b8aa",
        ["config.json", "vocab.txt", "tokenizer_config.json", "model.safetensors"],
    ),
}


def prepare(key):
    repo, revision, digest, files = MODELS[key]
    folder = ROOT / key
    folder.mkdir(parents=True, exist_ok=True)
    for name in files:
        dest = folder / name
        src = dest if dest.exists() else dest.with_suffix(".part")
        if src != dest:
            print("Downloading", repo, name, flush=True)
            url = f"https://huggingface.co/{repo}/resolve/{revision}/{name}"
            with urlopen(url, timeout=180) as response, src.open("wb") as out:
                copyfileobj(response, out)
        if name == "model.safetensors":
            with src.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                    raise ValueError(f"SHA-256 mismatch: {src}")
        if src != dest:
            src.replace(dest)
    return folder


if __name__ == "__main__":
    for model in MODELS:
        print(prepare(model))
