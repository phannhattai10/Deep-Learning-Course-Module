# Lab 3 – Phân tích cảm xúc và phân loại văn bản với Hugging Face

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%203.png)

## Dữ liệu cho hai bài

**Bài 1** dùng một câu mẫu để tách token và dự đoán cảm xúc. Có thể thử câu “I loved the acting, but the ending felt rushed.” Bài này không cần tải bộ dữ liệu riêng.

**Bài 2** cho phép chọn bộ văn bản hai lớp. Lab này dùng [Rotten Tomatoes trên Hugging Face](https://huggingface.co/datasets/cornell-movie-review-data/rotten_tomatoes/tree/aa13bc287fa6fcab6daf52f0dfb9994269ffea28). Cột `text` chứa nhận xét phim tiếng Anh, cột `label` có giá trị `0` cho cảm xúc tiêu cực và `1` cho tích cực.

| Tệp trong `data/rotten_tomatoes/` | Tiêu cực | Tích cực | Tổng | Mục đích |
| --- | ---: | ---: | ---: | --- |
| `train.parquet` | 4.265 | 4.265 | 8.530 | Tinh chỉnh mô hình |
| `validation.parquet` | 533 | 533 | 1.066 | Chọn siêu tham số và checkpoint |
| `test.parquet` | 533 | 533 | 1.066 | Đánh giá sau khi chọn mô hình |

### Tải lại dữ liệu

Từ thư mục gốc repo, chạy trong môi trường Python của dự án.

```powershell
python -m pip install pyarrow
python lab3/data/download_rotten_tomatoes.py
```

[Script](data/download_rotten_tomatoes.py) tải các tệp còn thiếu và kiểm tra SHA-256, số dòng, nhãn và văn bản trống. Các tệp Parquet được giữ cục bộ. Khi đã đủ ba tệp, có thể chạy lại script để kiểm tra ngoại tuyến.

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
