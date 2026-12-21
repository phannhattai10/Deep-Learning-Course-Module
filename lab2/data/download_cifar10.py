"""Tải CIFAR-10 vào thư mục chứa script và kiểm tra hai tập ảnh."""

from collections import Counter
from pathlib import Path

from torchvision.datasets import CIFAR10


def main():
    root = Path(__file__).resolve().parent
    for train, size in [(True, 50000), (False, 10000)]:
        dataset = CIFAR10(root=root, train=train, download=True)
        expected = {i: size // 10 for i in range(10)}
        if dataset.data.shape != (size, 32, 32, 3) or Counter(dataset.targets) != expected:
            raise ValueError("Kích thước ảnh hoặc số lượng nhãn không đúng.")
        print("Train" if train else "Test", dataset.data.shape, Counter(dataset.targets))
    print(dataset.classes)


if __name__ == "__main__":
    main()
