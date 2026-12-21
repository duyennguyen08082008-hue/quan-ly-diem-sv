import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# ---------- Tạo dữ liệu (giống code trên Colab) ----------
data = {
    "Họ tên":     ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8, 8, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ":    [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
    "Cuối kỳ":    [8.0, 8.5, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.5],
}
df = pd.DataFrame(data)

# Điểm tổng kết = 20% CC + 30% GK + 50% CK
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)


# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# ---------- Tiêu đề ----------
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# ---------- Bảng điểm ----------
st.subheader("Bảng điểm")
st.dataframe(df, use_container_width=True, hide_index=True)

# ---------- Thống kê ----------
st.subheader("Thống kê")
sv_cao = df.loc[df["Tổng kết"].idxmax()]
sv_thap = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5).sum())

c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{df['Tổng kết'].mean():.2f}")
c2.metric("Số sinh viên đạt", so_dat)

st.write(f"**Điểm tổng kết cao nhất:** {sv_cao['Họ tên']} ({sv_cao['Tổng kết']})")
st.write(f"**Điểm tổng kết thấp nhất:** {sv_thap['Họ tên']} ({sv_thap['Tổng kết']})")

# ---------- Chọn sinh viên ----------
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten].iloc[0]

a, b, c = st.columns(3)
a.metric("Chuyên cần", sv["Chuyên cần"])
b.metric("Giữa kỳ", sv["Giữa kỳ"])
c.metric("Cuối kỳ", sv["Cuối kỳ"])
d, e = st.columns(2)
d.metric("Điểm tổng kết", sv["Tổng kết"])
e.metric("Xếp loại", sv["Xếp loại"])

# ---------- Biểu đồ cột ----------
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ tên"], df["Tổng kết"], color="#4C8BF5")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
st.pyplot(fig)

# ---------- Chân trang ----------
st.markdown("---")
st.markdown(
    "<small>Người thực hiện: Nguyễn Thị Mỹ Duyên - MSSV: 051308002111</small>",
    unsafe_allow_html=True,
)
