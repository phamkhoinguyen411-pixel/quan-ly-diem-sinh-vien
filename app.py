"""Web App quản lý điểm sinh viên - thực hành Python/Pandas/Streamlit."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container {max-width:1180px;padding-top:2rem;padding-bottom:2.5rem;}
        [data-testid="stAppViewContainer"] {background:#f7f9fc;}
        [data-testid="stSidebar"] {background:#eef3fa;}
        .hero {padding:1.55rem 1.8rem;border-radius:18px;
            background:linear-gradient(115deg,#123c69 0%,#1f6e9f 58%,#3b91b5 100%);
            color:white;margin-bottom:1.2rem;}
        .hero h1 {color:white;font-size:2rem;margin:0 0 .35rem 0;font-weight:750;}
        .hero p {color:#eaf4fb;margin:0;font-size:1rem;}
        div[data-testid="stMetric"] {background:white;border:1px solid #e4eaf2;
            padding:15px 17px;border-radius:14px;box-shadow:0 2px 8px rgba(25,50,80,.04);}
        div[data-testid="stMetricLabel"] p {color:#63748a;font-size:.9rem;}
        div[data-testid="stMetricValue"] {color:#173b5e;font-weight:750;}
        .section-note {color:#64748b;font-size:.92rem;margin-top:-.4rem;}
        .formula {background:white;border-left:4px solid #2878a8;padding:13px 17px;
            border-radius:8px;margin:.4rem 0 1rem 0;color:#24364b;}
        .footer {text-align:center;color:#8794a5;font-size:.82rem;padding-top:1rem;}
        h2,h3 {color:#173b5e;}
    </style>
    """,
    unsafe_allow_html=True,
)

# 1. Tạo dữ liệu 10 sinh viên theo bài thực hành.
@st.cache_data
def tao_du_lieu() -> pd.DataFrame:
    data = {
        "Họ và tên": ["An", "Bình", "Lan", "Hoa", "Anh", "Dũng", "Chi", "Hà", "Phúc", "Trang"],
        "Điểm chuyên cần": [8.0, 9.0, 7.5, 7.0, 9.5, 9.0, 7.8, 8.5, 6.0, 7.8],
        "Điểm giữa kỳ": [7.5, 5.5, 7.6, 9.0, 8.7, 6.5, 8.5, 9.0, 10.0, 8.5],
        "Điểm cuối kỳ": [8.0, 8.0, 9.5, 7.5, 8.0, 6.5, 9.5, 8.0, 5.5, 8.5],
    }
    return pd.DataFrame(data)

# 2. Xếp loại sinh viên.
def xep_loai(diem: float) -> str:
    if diem >= 8.5:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"

# 3. Tính điểm tổng kết theo đúng đề: 20% + 30% + 50%.
@st.cache_data
def tao_bang_diem() -> pd.DataFrame:
    df = tao_du_lieu().copy()
    df["Tong_ket"] = (
        0.2 * df["Điểm chuyên cần"]
        + 0.3 * df["Điểm giữa kỳ"]
        + 0.5 * df["Điểm cuối kỳ"]
    )
    df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
    return df

bang_diem = tao_bang_diem()

# Thanh bên.
with st.sidebar:
    st.markdown("## 📚 Quản lý điểm")
    st.caption("Ứng dụng thực hành Python · Pandas · Streamlit")
    st.divider()
    st.markdown("**Công thức tính điểm**")
    st.latex(r"TK = 0.2CC + 0.3GK + 0.5CK")
    st.markdown("**Quy định xếp loại**")
    st.markdown(
        "- **Giỏi:** từ 8.5 trở lên\n"
        "- **Khá:** từ 7.0 đến dưới 8.5\n"
        "- **Trung bình:** từ 5.0 đến dưới 7.0\n"
        "- **Yếu:** dưới 5.0"
    )
    st.divider()
    st.caption("Dữ liệu gồm 10 sinh viên trong bài thực hành.")

# Tiêu đề trang.
st.markdown(
    """
    <div class="hero">
        <h1>QUẢN LÝ ĐIỂM SINH VIÊN</h1>
        <p>Theo dõi bảng điểm, kết quả học tập và thống kê của 10 sinh viên.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="formula"><b>Công thức điểm tổng kết:</b> '
    '20% × Chuyên cần + 30% × Giữa kỳ + 50% × Cuối kỳ</div>',
    unsafe_allow_html=True,
)

# 4. Thống kê tổng quan.
diem_trung_binh = float(bang_diem["Tong_ket"].mean())
sv_cao_nhat = bang_diem.loc[bang_diem["Tong_ket"].idxmax()]
sv_thap_nhat = bang_diem.loc[bang_diem["Tong_ket"].idxmin()]
so_sv_dat = int((bang_diem["Tong_ket"] >= 5).sum())
so_sv_gioi = int((bang_diem["Xep_loai"] == "Giỏi").sum())

st.subheader("Tổng quan kết quả")
st.markdown(
    '<p class="section-note">Các chỉ số được tính trực tiếp từ bảng điểm bên dưới.</p>',
    unsafe_allow_html=True,
)
m1, m2, m3, m4 = st.columns(4)
m1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}/10")
m2.metric("Sinh viên đạt", f"{so_sv_dat}/{len(bang_diem)}")
m3.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}", str(sv_cao_nhat["Họ và tên"]))
m4.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}", str(sv_thap_nhat["Họ và tên"]))

# 5. Bảng điểm.
st.subheader("1. Bảng điểm của 10 sinh viên")
st.markdown(
    '<p class="section-note">Điểm chuyên cần, giữa kỳ, cuối kỳ, tổng kết và xếp loại.</p>',
    unsafe_allow_html=True,
)
bang_hien_thi = bang_diem.rename(
    columns={"Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}
).copy()
bang_hien_thi["Tổng kết"] = bang_hien_thi["Tổng kết"].round(2)
st.dataframe(
    bang_hien_thi,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Điểm chuyên cần": st.column_config.NumberColumn(format="%.1f"),
        "Điểm giữa kỳ": st.column_config.NumberColumn(format="%.1f"),
        "Điểm cuối kỳ": st.column_config.NumberColumn(format="%.1f"),
        "Tổng kết": st.column_config.NumberColumn(format="%.2f"),
    },
)
st.download_button(
    "⬇️ Tải bảng điểm dạng CSV",
    data=bang_hien_thi.to_csv(index=False).encode("utf-8-sig"),
    file_name="bang_diem_10_sinh_vien.csv",
    mime="text/csv",
)

# 6. Thống kê chi tiết.
st.subheader("2. Thống kê kết quả học tập")
left, right = st.columns(2)
with left:
    st.markdown(
        f"**Sinh viên có điểm tổng kết cao nhất:** {sv_cao_nhat['Họ và tên']} "
        f"({sv_cao_nhat['Tong_ket']:.2f} điểm – {sv_cao_nhat['Xep_loai']})."
    )
    st.markdown(
        f"**Sinh viên có điểm tổng kết thấp nhất:** {sv_thap_nhat['Họ và tên']} "
        f"({sv_thap_nhat['Tong_ket']:.2f} điểm – {sv_thap_nhat['Xep_loai']})."
    )
with right:
    st.markdown(f"**Số sinh viên đạt (điểm tổng kết ≥ 5):** {so_sv_dat} sinh viên.")
    st.markdown(f"**Số sinh viên xếp loại Giỏi:** {so_sv_gioi} sinh viên.")

# 7. Tra cứu theo sinh viên.
st.subheader("3. Tra cứu điểm theo sinh viên")
ten_sinh_vien = st.selectbox("Chọn một sinh viên:", bang_diem["Họ và tên"].tolist())
sv = bang_diem.loc[bang_diem["Họ và tên"] == ten_sinh_vien].iloc[0]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Chuyên cần", f"{sv['Điểm chuyên cần']:.1f}/10")
c2.metric("Giữa kỳ", f"{sv['Điểm giữa kỳ']:.1f}/10")
c3.metric("Cuối kỳ", f"{sv['Điểm cuối kỳ']:.1f}/10")
c4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}/10")
st.info(f"Xếp loại của **{ten_sinh_vien}**: **{sv['Xep_loai']}**")

# 8. Biểu đồ điểm tổng kết.
st.subheader("4. Biểu đồ điểm tổng kết")
st.markdown(
    '<p class="section-note">So sánh điểm tổng kết của 10 sinh viên trên thang điểm 10.</p>',
    unsafe_allow_html=True,
)
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.barh(bang_diem["Họ và tên"], bang_diem["Tong_ket"], color="#3182bd", height=0.62)
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=14, pad=14)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis="x", linestyle="--", alpha=0.25)
ax.set_axisbelow(True)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
for i, value in enumerate(bang_diem["Tong_ket"]):
    ax.text(value + 0.08, i, f"{value:.2f}", va="center", fontsize=9, color="#24364b")
fig.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)

# 9. Thông tin người tạo (điền thông tin cá nhân trước khi nộp).
TEN_NGUOI_TAO = "[Phạm Hoàng Lam]"
MSSV_NGUOI_TAO = "[044208000134]"
st.divider()
st.markdown(
    f'<div class="footer">Người tạo ứng dụng: {TEN_NGUOI_TAO} '
    f'| MSSV: {MSSV_NGUOI_TAO}<br>Ứng dụng thực hành Python – Pandas – Streamlit</div>',
    unsafe_allow_html=True,
)

# Nếu đặt file Bao_cao_ket_qua_Colab.pdf cạnh app.py, người dùng có thể tải tại đây.
pdf_path = Path(__file__).parent / "Bao_cao_ket_qua_Colab.pdf"
if pdf_path.exists():
    st.download_button(
        "📄 Tải báo cáo PDF kết quả chạy Colab",
        data=pdf_path.read_bytes(),
        file_name="Quan_ly_diem_sinh_vien_Python.pdf",
        mime="application/pdf",
    )
