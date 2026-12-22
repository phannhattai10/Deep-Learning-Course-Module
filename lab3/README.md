# Lab 3 – Phân tích cảm xúc và phân loại văn bản với Hugging Face

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%203.png)

## Cách chạy trên CPU

Từ gốc repo, dùng Python 3.12. Bỏ qua dòng đầu nếu đã có môi trường ảo của dự án.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r lab3/requirements.txt
.\.venv\Scripts\python.exe lab3/data/download_rotten_tomatoes.py
.\.venv\Scripts\python.exe lab3/data/download_models.py
```

Chọn kernel của `.venv` trong VS Code hoặc Jupyter rồi dùng **Run All**. Hai notebook chạy độc lập.

1. [Phân tích cảm xúc](notebook/01_sentiment_analysis.ipynb) dùng DistilBERT đã học trên SST-2 để xem token, attention mask và xác suất của từng nhãn. Ngoài câu mẫu, bài dùng hai nhận xét từ tập train Rotten Tomatoes.
2. [Tinh chỉnh BERT](notebook/02_finetuning.ipynb) dùng Hugging Face Trainer để cập nhật toàn bộ BERT nhỏ trên Rotten Tomatoes, chọn checkpoint theo macro F1 validation và đánh giá trên test.

[Script chuẩn bị mô hình](data/download_models.py) tải khoảng 286 MB lần đầu, cố định phiên bản và kiểm tra SHA-256 của trọng số. Khi đủ dữ liệu và trọng số, có thể chạy ngoại tuyến. Thư mục `data/models`, `data/cache` và `checkpoints` được giữ cục bộ. Bản tốt nhất kèm tokenizer nằm trong `checkpoints/<thời điểm chạy>/best/`.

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

## Kết quả thực nghiệm

**Bài 1.** DistilBERT chọn nhãn tiêu cực cho câu mẫu có hai vế với điểm 99,70%. Thêm “not” vào “The movie was enjoyable.” làm điểm tích cực giảm từ 99,99% xuống 0,02%. Đây là [năm ví dụ minh họa](figures/sentiment_scores.png), không dùng để xếp hạng mô hình.

**Bài 2.** Tinh chỉnh toàn bộ 4.386.178 tham số của BERT hai lớp với AdamW, batch 32, tốc độ học tối đa 0,00005 và seed 42. Chỉ 6 trong 8.530 câu train vượt giới hạn 64 token. Epoch 4 đạt macro F1 validation cao nhất (74,95%).

| Phương pháp | Accuracy test | Macro F1 test |
| --- | ---: | ---: |
| Luôn chọn tiêu cực | 50,00% | 33,33% |
| BERT sau tinh chỉnh | 75,70% | 75,70% |

Mô hình phân loại đúng 401 câu tiêu cực và 406 câu tích cực. Tổng cộng có 259 lỗi, gồm 132 câu tiêu cực bị đoán là tích cực và 127 câu theo chiều ngược lại. Kết quả dựa trên một lần chạy với dữ liệu tiếng Anh.

[Phân bố dữ liệu](figures/train_distribution.png) · [Đường học](figures/training_curves.png) · [Ma trận nhầm lẫn](figures/test_results.png) · [Lịch sử từng epoch](figures/training_history.csv) · [Chỉ số test](figures/test_metrics.json)

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
