# Lab 1 – Phân loại ảnh FashionMNIST với PyTorch

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%201.png)

## Chạy lại thí nghiệm

Đã kiểm thử trên Windows với Python 3.12 và CPU. Từ thư mục gốc của repo, tạo môi trường và cài thư viện trong PowerShell nếu chưa có.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r lab1/requirements.txt
```

Mở hai notebook trong VS Code có tiện ích Jupyter, chọn kernel của `.venv` và chạy **Run All** theo thứ tự sau.

1. [Huấn luyện](notebook/01_training.ipynb) tải FashionMNIST vào `data/` trong lần chạy đầu, so sánh hai mạng và tạo `data/best_mlp.pt`.
2. [Đánh giá](notebook/02_evaluation.ipynb) tải lại mô hình, đánh giá trên 10.000 ảnh và phân tích lỗi theo lớp.

Dữ liệu và trọng số được tạo cục bộ. Cả hai notebook đã lưu kết quả để có thể đọc trực tiếp trên GitHub.

## Kết quả

[Báo cáo ngắn](docs/bao-cao.md) · [Ảnh mẫu](figures/samples.png) · [Loss và accuracy](figures/learning_curves.png) · [Dự đoán](figures/predictions.png) · [Ma trận nhầm lẫn](figures/confusion_matrix.png)

## Cấu trúc

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
