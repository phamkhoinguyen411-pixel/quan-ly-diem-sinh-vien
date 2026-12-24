# QUẢN LÝ ĐIỂM SINH VIÊN – Streamlit Web App

Ứng dụng thực hành Python, Pandas, Matplotlib và Streamlit. Web App cung cấp bảng điểm của 10 sinh viên, công thức tính tổng kết, xếp loại, thống kê, tra cứu từng sinh viên và biểu đồ cột ngang.

## Dữ liệu và công thức

Điểm tổng kết = 20% × Chuyên cần + 30% × Giữa kỳ + 50% × Cuối kỳ

- Giỏi: từ 8.5 trở lên.
- Khá: từ 7.0 đến dưới 8.5.
- Trung bình: từ 5.0 đến dưới 7.0.
- Yếu: dưới 5.0.

## Chạy trên máy tính

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Triển khai trên Streamlit Community Cloud

1. Mở https://share.streamlit.io/ và đăng nhập bằng GitHub.
2. Chọn **Create app**.
3. Chọn repository `phamkhoinguyen411-pixel/quan-ly-diem-sinh-vien`.
4. Chọn branch `main`, file chính `app.py`.
5. Chọn **Deploy**. Khi ứng dụng khởi chạy thành công, Streamlit sẽ cung cấp URL công khai dạng `*.streamlit.app`.

## Thông tin người tạo

Mở cuối file `app.py`, thay `[ĐIỀN HỌ VÀ TÊN]` và `[ĐIỀN MSSV]` bằng thông tin của người nộp bài.

## Báo cáo PDF (tùy chọn)

Nếu muốn có nút tải PDF kết quả Colab trong ứng dụng, đặt file `Bao_cao_ket_qua_Colab.pdf` cùng thư mục với `app.py` trước khi triển khai.
