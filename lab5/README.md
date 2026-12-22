# Lab 5 – Biểu diễn dữ liệu chuỗi cho RNN

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%205.png)

## Dữ liệu thực hành

Đề cho phép tự chọn văn bản. Lab 5 dùng hai nguồn theo các ví dụ trong đề.

| Tệp trong `lab5/data/` | Quy mô | Nội dung thực hành |
| --- | ---: | --- |
| `tinyshakespeare/input.txt` | 1.115.394 ký tự | Ánh xạ 65 ký tự phân biệt sang số nguyên và vector one-hot, tạo chuỗi đầu vào cho RNN. |
| `ag_news/train.parquet` | 120.000 mẫu | Xây dựng từ vựng, học embedding, đệm và cắt các chuỗi từ có độ dài khác nhau. |
| `ag_news/test.parquet` | 7.600 mẫu | Đánh giá bằng từ vựng và quy tắc tiền xử lý đã chọn trên tập huấn luyện. |

[Tiny Shakespeare](https://github.com/karpathy/char-rnn/tree/6f9487a6fe5b420b7ca9afb0d7c078e37c1d1b4e/data/tinyshakespeare) là một văn bản liên tục. Nếu dự đoán ký tự tiếp theo, hãy chia văn bản theo vị trí trước khi tạo cửa sổ trượt để tránh trùng đoạn giữa các tập.

[AG News](https://huggingface.co/datasets/fancyzhx/ag_news/tree/eb185aade064a813bc0b7f42de02595523103ca4) có cột `text` và `label`. Bản dùng ở đây đánh số từ 0 đến 3 theo thứ tự World, Sports, Business và Sci/Tech. Mỗi lớp có 30.000 mẫu train và 1.900 mẫu test. Nếu cần validation, tách từ train trước khi xây dựng từ vựng.

## Tải và kiểm tra

Từ thư mục gốc repo, chạy trong môi trường Python của dự án.

```powershell
python -m pip install pyarrow
python lab5/data/download_data.py
```

[Script](data/download_data.py) tải tệp còn thiếu, đối chiếu SHA-256 và kiểm tra nhãn cùng nội dung AG News. Khi đã đủ tệp, có thể chạy lại ngoại tuyến. Dữ liệu được giữ cục bộ và Git bỏ qua hai thư mục chứa dữ liệu.

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
