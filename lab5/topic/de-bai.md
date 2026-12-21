# Lab 5 – Biểu diễn dữ liệu chuỗi cho RNN

[Xem ảnh đề gốc](Lab%205.png)

Để đưa dữ liệu chuỗi vào mạng nơ-ron hồi tiếp (RNN), cần chuyển từng phần tử trong chuỗi thành dạng số.

## Mã hóa phần tử

- **Integer encoding** gán một số nguyên riêng cho từng từ hoặc từng loại.
- **One-hot encoding** biểu diễn mỗi phần tử bằng một vector nhị phân có giá trị 1 ở vị trí tương ứng và 0 ở các vị trí còn lại.
- **Embedding** học vector đặc có số chiều thấp để biểu diễn quan hệ ngữ nghĩa, đặc biệt hữu ích khi có nhiều giá trị phân biệt như các từ trong từ vựng.

## Xử lý chuỗi có độ dài khác nhau

- **Padding** thêm token đặc biệt vào các chuỗi ngắn cho đến khi chúng dài bằng chuỗi dài nhất.
- **Truncation** cắt bớt các chuỗi vượt quá độ dài tối đa đã chọn.

## Mã nguồn tham khảo trong đề

- [char-rnn](https://github.com/karpathy/char-rnn)
- [Word-Embedding-PyTorch](https://github.com/deependuJha/Word-Embedding-PyTorch)
