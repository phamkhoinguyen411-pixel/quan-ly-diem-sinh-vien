# QUẢN LÝ ĐIỂM SINH VIÊN – Streamlit Web App

Ứng dụng thực hành Python, Pandas, Matplotlib và Streamlit. Web App cung cấp bảng điểm của 10 sinh viên, công thức tính tổng kết, xếp loại, thống kê, tra cứu từng sinh viên và biểu đồ cột ngang.

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=phamkhoinguyen411-pixel%2Fquan-ly-diem-sinh-vien&branch=main&mainModule=app.py)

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

**Mở biểu mẫu triển khai đã điền sẵn repository:**  
https://share.streamlit.io/deploy?repository=phamkhoinguyen411-pixel%2Fquan-ly-diem-sinh-vien&branch=main&mainModule=app.py

Sau khi đăng nhập và kết nối GitHub, kiểm tra các thông tin:
- Repository: `phamkhoinguyen411-pixel/quan-ly-diem-sinh-vien`
- Branch: `main`
- Main file path: `app.py`

Sau đó nhấn **Deploy**. Streamlit sẽ tạo URL công khai dạng `*.streamlit.app` khi ứng dụng khởi chạy thành công.

## Thông tin người tạo

Mở cuối file `app.py`, thay `[ĐIỀN HỌ VÀ TÊN]` và `[ĐIỀN MSSV]` bằng thông tin của người nộp bài.

## Báo cáo PDF (tùy chọn)

Nếu muốn có nút tải PDF kết quả Colab trong ứng dụng, đặt file `Bao_cao_ket_qua_Colab.pdf` cùng thư mục với `app.py` trước khi triển khai.
