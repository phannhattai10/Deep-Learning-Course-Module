# Deep Learning Course Module

Kho bài thực hành Deep Learning bằng **Python và PyTorch**. Lab 1 và 2 tập trung vào phân loại ảnh. Lab 3 và 5 xử lý văn bản, từ dự đoán cảm xúc đến sinh lời thoại và phân loại tin tức.

Bạn có thể đọc trực tiếp **9 notebook đã lưu kết quả** trên GitHub. Mỗi notebook có một tài liệu Word tiếng Việt giải thích từng nhóm lệnh, công thức, ví dụ tính tay và cách đọc biểu đồ.

## Kết quả trên tập kiểm thử

| Lab | Dữ liệu và nhiệm vụ | Mô hình được chọn | Accuracy | Chỉ số bổ sung |
| --- | --- | --- | ---: | ---: |
| [1](lab1/) | FashionMNIST · Phân loại trang phục | MLP 256 neuron ẩn | 87,53% | Macro F1 87,43% |
| [2](lab2/) | CIFAR-10 · Phân loại ảnh màu | DenseNet-121 D | 79,70% | Macro F1 79,69% |
| [3](lab3/) | Rotten Tomatoes · Phân loại cảm xúc | BERT nhỏ sau tinh chỉnh | 75,70% | Macro F1 75,70% |
| [5.1](lab5/notebook/01_character_rnn.ipynb) | Tiny Shakespeare · Đoán ký tự tiếp theo | RNN | 40,65% | Perplexity 7,75 |
| [5.2](lab5/notebook/02_word_embeddings.ipynb) | AG News · Phân loại chủ đề | Embedding và GRU | 90,63% | Macro F1 90,62% |

**Cách đọc bảng.** Accuracy là tỷ lệ dự đoán đúng. Macro F1 lấy trung bình F1 của các lớp, mỗi lớp có trọng số bằng nhau. Perplexity đo mức độ bất định khi dự đoán ký tự, càng thấp càng tốt trên cùng tập dữ liệu và cách mã hóa. Mỗi hàng có nhiệm vụ và số nhãn khác nhau, vì vậy chỉ nên so sánh các mô hình trong cùng một bài.

[Lab 4](lab4/) đang chờ đề bài. Phần minh họa DistilBERT của Lab 3 dùng năm ví dụ riêng nên được trình bày trong phần Lab 3.

## Chạy notebook trên máy

Các bài đã chạy trên **Windows, Python 3.12 và CPU**. Hướng dẫn dưới đây dùng PowerShell và VS Code với hai tiện ích **Python** và **Jupyter**.

### 1. Mở repo và tạo môi trường

Nếu chưa có repo trên máy, chạy hai lệnh sau. Nếu đã clone, mở terminal tại thư mục gốc chứa `README.md` và các thư mục `lab1` đến `lab5`.

```powershell
git clone https://github.com/phannhattai10/Deep-Learning-Course-Module.git
cd Deep-Learning-Course-Module
```

Kiểm tra phiên bản Python và tạo môi trường ảo một lần. Bỏ qua lệnh thứ hai nếu đã có `.venv` dùng Python 3.12.

```powershell
python --version
python -m venv .venv
```

### 2. Cài thư viện và lấy dữ liệu

Chỉ cần chạy nhóm lệnh của Lab muốn học. Các lệnh gọi trực tiếp Python trong `.venv` nên bạn có thể dùng ngay mà không cần kích hoạt môi trường. Lần tải đầu cần Internet.

```powershell
# Lab 1 — Notebook 01 tự tải FashionMNIST
.\.venv\Scripts\python.exe -m pip install -r lab1/requirements.txt

# Lab 2 — Tải CIFAR-10. Notebook 01 sẽ tải trọng số ImageNet
.\.venv\Scripts\python.exe -m pip install -r lab2/requirements.txt
.\.venv\Scripts\python.exe lab2/data/download_cifar10.py

# Lab 3 — Tải Rotten Tomatoes, mô hình và tokenizer
.\.venv\Scripts\python.exe -m pip install -r lab3/requirements.txt
.\.venv\Scripts\python.exe lab3/data/download_rotten_tomatoes.py
.\.venv\Scripts\python.exe lab3/data/download_models.py

# Lab 5 — Tải Tiny Shakespeare và AG News
.\.venv\Scripts\python.exe -m pip install -r lab5/requirements.txt
.\.venv\Scripts\python.exe lab5/data/download_data.py
```

### 3. Chọn kernel và chạy theo thứ tự

1. Trong VS Code, dùng **File → Open Folder** để mở thư mục gốc repo.
2. Mở file `.ipynb` trong thư mục `notebook/` của Lab. Chọn **Select Kernel → Python Environments** và chọn `.venv\Scripts\python.exe` của repo.
3. Nhấn **Run All**. Chờ các ô chạy xong trước khi mở notebook phụ thuộc vào kết quả vừa tạo.

| Lab | Thứ tự chạy | Lý do |
| --- | --- | --- |
| 1 | [01 Huấn luyện](lab1/notebook/01_training.ipynb) → [02 Đánh giá](lab1/notebook/02_evaluation.ipynb) | Bài 02 cần trọng số `lab1/data/best_mlp.pt` do bài 01 lưu. |
| 2 | [01 Dữ liệu và mô hình](lab2/notebook/01_data_and_models.ipynb) → [02 Huấn luyện](lab2/notebook/02_training.ipynb) → [03 Đánh giá](lab2/notebook/03_evaluation.ipynb) | Bài 01 trích đặc trưng, bài 02 chọn và lưu mô hình, bài 03 nạp lại để đo trên test. |
| 3 | [01 Phân tích cảm xúc](lab3/notebook/01_sentiment_analysis.ipynb) hoặc [02 Tinh chỉnh BERT](lab3/notebook/02_finetuning.ipynb) | Hai bài độc lập sau khi tải dữ liệu và mô hình. |
| 5 | [01 RNN ký tự](lab5/notebook/01_character_rnn.ipynb) hoặc [02 Embedding và GRU](lab5/notebook/02_word_embeddings.ipynb) | Mỗi bài dùng một bộ dữ liệu và tự huấn luyện mô hình riêng. |

**Nếu gặp lỗi**, kiểm tra kernel khi thấy `ModuleNotFoundError`. Nếu thiếu dữ liệu hoặc trọng số, kiểm tra các lệnh tải ở bước 2 và notebook cần chạy trước trong bảng. Với Lab 2, quá trình trích đặc trưng trên CPU có thể mất nhiều phút. Xem tiến độ tại `lab2/data/cache/progress.txt`.

## Nội dung từng Lab

Trong các bài huấn luyện, **train** dùng để học trọng số, **validation** dùng để chọn mô hình và **test** dùng để đánh giá sau khi đã chọn. Các số liệu dưới đây lấy từ lần chạy đã lưu trong repo.

### Lab 1 — Phân loại trang phục bằng mạng MLP

**Dữ liệu.** FashionMNIST gồm 70.000 ảnh xám 28 × 28 pixel thuộc 10 lớp. Tập train có 54.000 ảnh, validation có 6.000 ảnh và test có 10.000 ảnh. Ảnh được chuẩn hóa bằng thống kê của tập train.

**Thí nghiệm.** Mỗi ảnh được trải phẳng thành 784 giá trị. Hai mạng MLP dùng lớp ẩn 64 hoặc 256 neuron, cùng hàm kích hoạt ReLU, bộ tối ưu Adam, batch 256 và 8 epoch. Bài đánh giá nạp lại mô hình có accuracy validation cao nhất và đối chiếu dự đoán với nhãn thật.

**Kết quả.** Tăng độ rộng lớp ẩn từ 64 lên 256 giúp accuracy validation tăng từ 87,20% lên 88,35%. Mạng 256 neuron ở epoch 6 phân loại đúng **8.753/10.000 ảnh test**. Trong 1.000 ảnh Shirt, mô hình nhận đúng 631 ảnh và nhầm 146 ảnh thành T-shirt/top.

[Đề bài](lab1/topic/de-bai.md) · [Tài liệu Word](lab1/docs/) · [Báo cáo](lab1/docs/bao-cao.md) · [Đường học](lab1/figures/learning_curves.png) · [Ma trận nhầm lẫn](lab1/figures/confusion_matrix.png)

### Lab 2 — Học chuyển giao với ResNet-18 và DenseNet-121

**Dữ liệu.** CIFAR-10 có 60.000 ảnh RGB 32 × 32 thuộc 10 lớp, chia thành 45.000 ảnh train, 5.000 ảnh validation và 10.000 ảnh test. Notebook đổi kích thước ảnh thành 64 × 64 và chuẩn hóa theo ImageNet. Chỉ cần tải trọng số đã học trên ImageNet.

**Thí nghiệm.** Bảy cấu hình chạy 6 epoch mỗi cấu hình. Các lớp tích chập giữ nguyên trọng số. Cấu hình A–C thay đổi tốc độ học hoặc kích thước batch khi học lớp phân loại mới. Cấu hình D của DenseNet-121 học thêm 2.048 tham số ở lớp BatchNorm cuối. TensorBoard ghi lại loss và accuracy qua từng epoch.

**Kết quả.** DenseNet-121 D đạt **81,00% accuracy validation** ở epoch 4, cao hơn cấu hình A của cùng mạng 1,68 điểm phần trăm. Mô hình này nhận đúng **7.970/10.000 ảnh test**. Hai chiều nhầm lẫn giữa chó và mèo chiếm 283 trong 2.030 lỗi.

Để so sánh các lượt chạy, mở terminal thứ hai tại gốc repo sau khi notebook 02 bắt đầu ghi log. Chạy lệnh dưới đây, mở địa chỉ mà TensorBoard in ra và chọn **Scalars**.

```powershell
.\.venv\Scripts\tensorboard.exe --logdir lab2/runs
```

[Đề bài](lab2/topic/de-bai.md) · [Tài liệu Word](lab2/docs/) · [Bảng 42 epoch](lab2/figures/experiments.csv) · [So sánh cấu hình](lab2/figures/validation_grid.png) · [Ma trận nhầm lẫn](lab2/figures/confusion_matrix.png)

### Lab 3 — Phân tích cảm xúc với Hugging Face

**Dữ liệu.** Rotten Tomatoes gồm 10.662 nhận xét phim tiếng Anh chia đều giữa hai nhãn tiêu cực và tích cực. Có 8.530 câu train, 1.066 câu validation và 1.066 câu test.

**Bài 1 · Dùng DistilBERT đã học trên SST-2.** Quan sát cách mô hình tách câu thành token, tạo attention mask và tính xác suất cho từng nhãn. Khi thêm từ “not” vào “The movie was enjoyable.”, điểm tích cực giảm từ 99,99% xuống 0,02%. Hai con số này là điểm của từng câu trong [năm ví dụ minh họa](lab3/figures/sentiment_scores.png).

**Bài 2 · Tinh chỉnh BERT trên Rotten Tomatoes.** Dùng Hugging Face Trainer và AdamW để cập nhật toàn bộ 4.386.178 tham số của BERT nhỏ. Mỗi câu được giới hạn ở 64 token. Epoch 4 đạt macro F1 validation cao nhất, 74,95%. Trên test, mô hình nhận đúng **807/1.066 câu** gồm 401 câu tiêu cực và 406 câu tích cực. Accuracy đạt 75,70% so với 50% khi luôn chọn một nhãn.

[Đề bài](lab3/topic/de-bai.md) · [Tài liệu Word](lab3/docs/) · [Đường học](lab3/figures/training_curves.png) · [Ma trận nhầm lẫn](lab3/figures/test_results.png) · [Chỉ số test](lab3/figures/test_metrics.json)

### Lab 5 — Biểu diễn chuỗi bằng ký tự và từ

#### Bài 1 · Dự đoán ký tự tiếp theo trên Tiny Shakespeare

Văn bản gồm **1.115.394 ký tự** với 65 ký tự phân biệt. Notebook chia văn bản theo thứ tự 80% train, 10% validation và 10% test trước khi tạo các đoạn dài 64 bước. Mỗi ký tự được gán một ID rồi chuyển thành vector one-hot. Nhãn ở mỗi bước là ký tự đứng ngay sau đầu vào.

RNN có 96 chiều trạng thái ẩn. Epoch 6 cho loss validation thấp nhất. Mô hình đoán đúng **45.341/111.539 vị trí test**, đạt 40,65% so với 14,90% nếu luôn đoán dấu cách. Phần cuối sinh lời thoại từ cùng một lời nhắc ở nhiệt độ 0,6 và 1,0 để quan sát sự thay đổi về độ đa dạng.

[Mã hóa ký tự](lab5/figures/char_encoding.png) · [Đường học](lab5/figures/char_learning.png) · [Xác suất ký tự tiếp theo](lab5/figures/char_next.png) · [Chỉ số test](lab5/figures/char_metrics.json)

#### Bài 2 · Phân loại chủ đề trên AG News

AG News có 120.000 bản tin ban đầu để phát triển mô hình và 7.600 bản tin test thuộc bốn chủ đề World, Sports, Business và Sci/Tech. Sau khi xử lý tin trùng, nhãn mâu thuẫn và nội dung trùng với test, còn **107.765 tin train và 11.974 tin validation**.

Notebook xây từ điển 20.000 mục từ train, cắt mỗi tin ở 64 token và đệm các tin ngắn theo từng batch. Mô hình học vector từ 64 chiều cùng GRU, dùng mặt nạ để bỏ qua phần đệm khi lấy trung bình trạng thái. Bài thực hành cũng so sánh độ tương đồng cosine giữa các từ trước và sau khi học.

Epoch 3 cho loss validation thấp nhất. GRU phân loại đúng **6.888/7.600 bản tin test**. Trong 712 lỗi, có 149 tin Sci/Tech bị đoán thành Business và 147 tin bị nhầm theo chiều ngược lại.

[Đề Lab 5](lab5/topic/de-bai.md) · [Tài liệu Word](lab5/docs/) · [Cắt và đệm chuỗi](lab5/figures/news_padding.png) · [So sánh embedding](lab5/figures/news_embeddings.png) · [Ma trận nhầm lẫn](lab5/figures/news_confusion.png) · [Chỉ số test](lab5/figures/news_metrics.json)

## Tìm tệp trong mỗi Lab

| Đường dẫn | Nội dung |
| --- | --- |
| `topic/` | Đề bài tiếng Việt và ảnh đề gốc |
| `notebook/` | Mã nguồn, giải thích và kết quả đã chạy |
| `docs/` | Tài liệu Word cùng tên với notebook tương ứng |
| `data/` | Dữ liệu tải về máy và script chuẩn bị nếu có |
| `figures/` | Biểu đồ PNG và các bảng CSV, JSON nếu có |
| `requirements.txt` | Phiên bản thư viện của từng Lab đã hoàn thành |
| `README.md` | Hướng dẫn riêng và thông tin chi tiết của Lab |

Dữ liệu gốc, trọng số, bộ nhớ đệm và log huấn luyện được tạo trên máy khi chạy. Chạy lại notebook có thể ghi đè hình và tệp kết quả cùng tên. Nếu muốn so sánh hai lần chạy, hãy sao lưu thư mục `figures/` trước khi chạy lại.
