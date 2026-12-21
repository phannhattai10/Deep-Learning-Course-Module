# Lab 3 – Phân tích cảm xúc và phân loại văn bản với Hugging Face

[Xem ảnh đề gốc](Lab%203.png)

## Bài 1. Phân tích cảm xúc

1. Cài thư viện `transformers`.
2. Chọn mô hình phân tích cảm xúc đã huấn luyện từ Hugging Face Hub.
3. Tách một câu mẫu thành các token.
4. Dùng mô hình để phân tích cảm xúc của câu đó.

## Bài 2. Tinh chỉnh mô hình phân loại văn bản nhị phân

1. Cài `transformers`, `datasets` và `evaluate`.
2. Tải bộ dữ liệu văn bản đơn giản gồm hai lớp.
3. Tải mô hình đã huấn luyện và tokenizer tương ứng.
4. Tiền xử lý dữ liệu theo định dạng đầu vào của mô hình.
5. Thiết lập tham số huấn luyện.
6. Tạo đối tượng `Trainer` và tinh chỉnh mô hình.
7. Đánh giá mô hình sau khi tinh chỉnh.

## Tài liệu trong đề

- [Fine-tune a pretrained model](https://huggingface.co/docs/transformers/en/training#fine-tune-a-pretrained-model)
- [Sentiment Analysis with Python](https://huggingface.co/blog/sentiment-analysis-python)
- [Sentiment Analysis Using Hugging Face](https://www.kaggle.com/code/gauravduttakiit/sentiment-analysis-using-hugging-face)
- [Fine Tuning BERT for Text Classification](https://www.kaggle.com/code/neerajmohan/fine-tuning-bert-for-text-classification)
