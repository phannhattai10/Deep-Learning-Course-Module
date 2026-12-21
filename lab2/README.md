# Lab 2 – Tinh chỉnh mạng nơ-ron đã huấn luyện với torchvision

[Đề bài tiếng Việt](topic/de-bai.md) · [Ảnh đề gốc](topic/Lab%202.png)

## Chạy thí nghiệm trên CPU

Từ thư mục gốc repo, dùng Python 3.12 và môi trường ảo của dự án. Nếu đã có `.venv` từ Lab 1, bỏ qua lệnh đầu.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r lab2/requirements.txt
.\.venv\Scripts\python.exe lab2/data/download_cifar10.py
```

Chọn kernel của `.venv` và chạy **Run All** theo thứ tự sau.

1. [Dữ liệu và kiến trúc mạng](notebook/01_data_and_models.ipynb) chia tập theo lớp, tải trọng số ImageNet, in hai kiến trúc và trích đặc trưng. Lần đầu cần Internet. Trên CPU, DenseNet có thể mất nhiều phút. Xem tiến độ trong `lab2/data/cache/progress.txt`.
2. [Huấn luyện và TensorBoard](notebook/02_training.ipynb) so sánh bảy cấu hình, lưu checkpoint tốt nhất mỗi lượt và kiểm tra log. Nếu chỉ đổi siêu tham số, có thể dùng lại đặc trưng của bước 1.
3. [Đánh giá](notebook/03_evaluation.ipynb) khôi phục mô hình thắng trên validation rồi đo kết quả trên toàn bộ tập test.

Để xem biểu đồ trực tiếp, mở terminal thứ hai ở gốc repo và chạy `.\.venv\Scripts\tensorboard.exe --logdir lab2/runs`. Mở địa chỉ localhost mà TensorBoard in ra, vào **Scalars**, chọn nhóm theo thời gian chạy và đặt **Smoothing** về 0 để đối chiếu với CSV.

Trọng số, đặc trưng và checkpoint nằm trong `lab2/data/torch` và `lab2/data/cache`. Nhật ký TensorBoard nằm ở `lab2/runs`. Các tệp này được tạo trên máy khi chạy notebook và không đưa lên Git.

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

## Kết quả trên CIFAR-10

Mỗi cấu hình chạy 6 epoch với Adam và cross-entropy. Dùng cùng cách chia 45.000 ảnh train, 5.000 ảnh validation, seed 42 và ảnh RGB 64 × 64 chuẩn hóa theo ImageNet. Trọng số tích chập giữ nguyên trong cả 7 lượt. A–C học lớp phân loại mới, D học thêm hai hệ số trên mỗi kênh của lớp BatchNorm cuối DenseNet.

| Mạng | Cấu hình | Tốc độ học | Batch | Epoch tốt nhất | Accuracy validation |
| --- | --- | ---: | ---: | ---: | ---: |
| ResNet-18 | A | 0,001 | 128 | 6 | 75,88% |
| ResNet-18 | B | 0,0003 | 128 | 6 | 75,44% |
| ResNet-18 | C | 0,001 | 256 | 5 | 75,90% |
| DenseNet-121 | A | 0,001 | 128 | 4 | 79,32% |
| DenseNet-121 | B | 0,0003 | 128 | 5 | 79,44% |
| DenseNet-121 | C | 0,001 | 256 | 4 | 79,50% |
| DenseNet-121 | D | 0,001 | 128 | 4 | 81,00% |

Ở cấu hình A, DenseNet-121 cao hơn ResNet-18 3,44 điểm phần trăm. Giảm tốc độ học làm điểm ResNet giảm 0,44 điểm nhưng DenseNet tăng 0,12 điểm. Tăng batch lên 256 chỉ giúp ResNet phân loại đúng thêm một ảnh validation ở epoch tốt nhất. Một lần chạy với một seed chưa đủ để kết luận batch lớn luôn tốt hơn.

![So sánh loss và accuracy validation](figures/validation_grid.png)

Tinh chỉnh thêm 2.048 tham số của norm5 giúp DenseNet-121 nhận đúng thêm 84 ảnh validation so với A. Từ epoch 4 đến 6, accuracy train tăng từ 81,31% lên 82,68% nhưng accuracy validation từ 81,00% xuống 80,52%. Dù loss validation ở epoch 6 thấp hơn, quy tắc ưu tiên accuracy giữ lại epoch 4. Loss xét cả xác suất của nhãn thật, còn accuracy chỉ xét nhãn có điểm cao nhất.

![Đường học của DenseNet-121 D](figures/learning_curves.png)

### Đánh giá mô hình đã chọn

DenseNet-121 D dự đoán đúng **7.970/10.000** ảnh test, đạt accuracy **79,70%**, macro F1 **79,69%** và loss **0,5856**. Accuracy test thấp hơn validation 1,30 điểm phần trăm. Chỉ mô hình được chọn bằng validation được đánh giá trên test.

Recall cao nhất thuộc về truck (908/1.000), thấp nhất là cat (678/1.000). Đọc hàng dog, cột cat cho thấy 144 ảnh chó bị nhận thành mèo. Chiều ngược lại có 139 ảnh. Cặp này chiếm 283 trong 2.030 lỗi. Ở ảnh số 37, mạng đoán truck với điểm 88,4% dù nhãn thật là automobile. Điểm softmax cao vẫn có thể đi kèm dự đoán sai.

[Ảnh mẫu](figures/samples.png) · [Bảng 42 epoch](figures/experiments.csv) · [Ma trận nhầm lẫn](figures/confusion_matrix.png) · [Dự đoán đúng và sai](figures/predictions.png)

## Cấu trúc thư mục

| Thư mục | Nội dung |
| --- | --- |
| [topic](topic/) | Ảnh và tệp đề bài |
| [docs](docs/) | Tài liệu giải thích kiến thức và phương pháp |
| [data](data/) | Dữ liệu dùng để phân tích |
| [notebook](notebook/) | Notebook và mã xử lý, phân tích dữ liệu |
| [figures](figures/) | Biểu đồ và ảnh kết quả |
