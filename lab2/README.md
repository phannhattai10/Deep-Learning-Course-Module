# Lab 2 – Tinh chỉnh mạng nơ-ron đã huấn luyện với torchvision

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%202.png)

## Dữ liệu cho Lab 2

Đề cho phép tự chọn dữ liệu. Lab này dùng [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) để so sánh các mô hình trên cùng 10 lớp ảnh RGB kích thước 32 × 32. ImageNet là nguồn huấn luyện của các trọng số có sẵn. Khi dùng các trọng số đó, chỉ cần tải trọng số tương ứng với từng mô hình.

Từ thư mục gốc repo, chạy lệnh sau trong môi trường Python đã cài PyTorch và torchvision.

```powershell
python lab2/data/download_cifar10.py
```

[Script tải dữ liệu](data/download_cifar10.py) dùng torchvision để kiểm tra và giải nén dữ liệu vào `lab2/data/cifar-10-batches-py/`. Git bỏ qua tệp nén và dữ liệu đã giải nén.

| Tập | Tổng số ảnh | Ảnh mỗi lớp | Cách sử dụng |
| --- | ---: | ---: | --- |
| Train | 50.000 | 5.000 | Tách validation từ tập này để chọn siêu tham số. |
| Test | 10.000 | 1.000 | Đánh giá sau khi chốt cấu hình. |

Khi đọc bằng `torchvision.datasets.CIFAR10`, đặt `root` trỏ đến thư mục `lab2/data` và chọn `train=True` hoặc `train=False`.

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
