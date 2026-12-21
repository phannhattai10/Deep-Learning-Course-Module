# Phân loại FashionMNIST với PyTorch

Mạng MLP có 256 neuron ở lớp ẩn phân loại đúng **8.753 trong 10.000 ảnh test**. Accuracy đạt **87,53%**, macro F1 đạt **87,43%** và cross-entropy loss là **0,3413**.

## Tăng độ rộng lớp ẩn có giúp ích không?

[Notebook huấn luyện](../notebook/01_training.ipynb) chia 60.000 ảnh thành 54.000 ảnh train và 6.000 ảnh validation, giữ tỷ lệ 10 lớp bằng nhau. Mỗi ảnh xám 28 × 28 được đưa về khoảng 0–1 rồi chuẩn hóa theo trung bình 0,28614 và độ lệch chuẩn 0,35308 của tập train.

Hai mạng dùng cùng thứ tự batch, seed 42, ReLU, Adam, tốc độ học 0,001, batch 256 và 8 epoch. Tiêu chí chọn mô hình là accuracy validation cao nhất.

| Số neuron ẩn | Số tham số | Epoch được chọn | Validation loss | Validation accuracy |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 50.890 | 6 | 0,3600 | 87,20% |
| 256 | 203.530 | 6 | 0,3321 | 88,35% |

Tăng độ rộng giúp phân loại đúng thêm 69 ảnh validation, tương đương **1,15 điểm phần trăm**, với số tham số gần gấp bốn. Kết quả này dựa trên một seed.

![Loss và accuracy qua 8 epoch](../figures/learning_curves.png)

Từ epoch 6 đến 8, train loss của mạng lớn giảm từ 0,2686 xuống 0,2430. Validation loss ở epoch 8 thấp hơn một chút nhưng accuracy chỉ đạt 88,23%. Loss xét xác suất dành cho nhãn đúng, còn accuracy chỉ xét nhãn đứng đầu. Vì vậy hai tiêu chí có thể chọn hai epoch khác nhau. Theo tiêu chí đã đặt, mô hình ở epoch 6 được lưu và kiểm tra lại trên 8 ảnh sau khi tải trọng số.

## Mô hình thường sai ở đâu?

[Notebook đánh giá](../notebook/02_evaluation.ipynb) dùng tập test riêng gồm 1.000 ảnh mỗi lớp. Accuracy test thấp hơn validation 0,82 điểm phần trăm.

![Ma trận nhầm lẫn theo số ảnh](../figures/confusion_matrix.png)

Mô hình nhận ra 963 trong 1.000 ảnh Trouser nhưng chỉ nhận ra 631 ảnh Shirt. Trong 369 ảnh Shirt bị bỏ sót, 146 ảnh bị đoán thành T-shirt/top. Chiều ngược lại có 71 ảnh. Hai lớp có thể khó phân biệt khi chi tiết cổ và tay áo chỉ chiếm vài pixel.

![Năm ảnh dự đoán đúng và năm ảnh dự đoán sai](../figures/predictions.png)

Ở ảnh số 40, mô hình gán điểm softmax 92,4% cho T-shirt/top dù nhãn thật là Shirt. Ví dụ này cho thấy điểm cao vẫn có thể đi kèm dự đoán sai. Một thí nghiệm tiếp theo có thể so sánh MLP với CNN trên cùng cách chia dữ liệu để kiểm tra liệu việc học đặc trưng cục bộ có cải thiện recall của Shirt hay không.
