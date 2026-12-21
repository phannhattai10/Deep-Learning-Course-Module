# Lab 2 – Tinh chỉnh mạng nơ-ron đã huấn luyện với torchvision

[Xem ảnh đề gốc](Lab%202.png)

## Mục tiêu

Tải mô hình từ `torchvision.models` và tinh chỉnh cho bài toán cụ thể.

## Các bước thực hiện

1. Cài PyTorch và torchvision bằng `pip install torch torchvision` nếu chưa có.
2. Tải mô hình như ResNet, VGG hoặc DenseNet với trọng số đã huấn luyện trên ImageNet. Đề gốc dùng `pretrained=True`.
3. In cấu trúc mô hình để xác định các lớp và tham số.
4. Thay lớp phân loại cuối cho khớp số lớp của bộ dữ liệu. Có thể đóng băng các lớp đầu để giữ nguyên trọng số hoặc mở khóa một số lớp cuối để tinh chỉnh.
5. Tải dữ liệu, tiền xử lý bằng `torchvision.transforms` và chia thành các batch bằng `torch.utils.data.DataLoader`.
6. Chọn hàm mất mát, bộ tối ưu và viết vòng lặp huấn luyện.
7. Đánh giá mô hình trên tập kiểm thử.

## Thí nghiệm

- Thử nhiều mô hình như VGG và DenseNet.
- Điều chỉnh tốc độ học, kích thước batch và các siêu tham số khác.
- Theo dõi quá trình huấn luyện bằng TensorBoard.
