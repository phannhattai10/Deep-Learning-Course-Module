# Lab 5 – Biểu diễn dữ liệu chuỗi cho RNN

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%205.png)

## Chạy hai notebook

Từ thư mục gốc repo, dùng Python 3.12. Bỏ qua dòng đầu nếu đã có môi trường ảo của dự án.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r lab5/requirements.txt
.\.venv\Scripts\python.exe lab5/data/download_data.py
```

Mở notebook trong VS Code hoặc Jupyter, chọn kernel của `.venv` rồi chạy **Run All**. Hai bài chạy độc lập trên CPU. Nếu dữ liệu đã có, quá trình chạy không cần kết nối mạng.

1. [Tiny Shakespeare](notebook/01_character_rnn.ipynb) chuyển ký tự thành ID và one-hot, tạo cặp lệch một vị trí, huấn luyện RNN dự đoán ký tự tiếp theo và sinh văn bản ở hai mức nhiệt độ.
2. [AG News](notebook/02_word_embeddings.ipynb) xây từ vựng trên train, cắt và đệm theo batch, học embedding cùng GRU, so sánh cosine trước và sau huấn luyện rồi phân tích lỗi theo chủ đề.

Mỗi notebook ghi biểu đồ, CSV theo epoch và JSON của tập test vào [figures](figures/). Thư mục `lab5/checkpoints/` giữ trọng số và từ điển cục bộ. Chạy lại sẽ thay thế các kết quả cùng tên.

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

## Kết quả đã chạy

| Bài toán | Epoch có loss validation thấp nhất | Accuracy test | Mốc so sánh |
| --- | ---: | ---: | ---: |
| Dự đoán ký tự tiếp theo, RNN | 6 | 40,65% | 14,90% nếu luôn đoán dấu cách |
| Phân loại chủ đề, GRU | 3 | 90,63% | 25% nếu luôn đoán một lớp |

Hai tỷ lệ đo hai nhiệm vụ khác nhau. Với Tiny Shakespeare, mỗi mục tiêu là một trong 65 ký tự. RNN có perplexity 7,75 trên 111.539 mục tiêu test. [One-hot và tần suất](figures/char_encoding.png) · [Đường học](figures/char_learning.png) · [Dự đoán sau tiền tố](figures/char_next.png) · [CSV](figures/char_history.csv) · [JSON](figures/char_metrics.json)

Với AG News, mỗi mục tiêu là một trong bốn chủ đề. Sau khi xử lý trùng lặp và nhãn mâu thuẫn, dùng 107.765 mẫu train và 11.974 mẫu validation. GRU nhận đúng 6.888/7.600 bản tin test, macro F1 đạt 90,62%. [Phân bố](figures/news_distribution.png) · [Padding và truncation](figures/news_padding.png) · [Đường học](figures/news_learning.png) · [Cosine của embedding](figures/news_embeddings.png) · [Ma trận nhầm lẫn](figures/news_confusion.png) · [CSV](figures/news_history.csv) · [JSON](figures/news_metrics.json)

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
