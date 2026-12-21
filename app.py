import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
tieude = ["Họ và tên:", "Điểm chuyên cần:", "Điểm giữa kỳ:", "Điểm cuối kỳ:"]
nguoi1 = ["Anh", 8, 9, 9]
nguoi2 = ["Bảo", 6, 7, 5]
nguoi3 = ["Chí", 4, 9, 7]
nguoi4 = ["Danh", 9, 10, 8]
nguoi5 = ["Giang", 9, 9, 10]
nguoi6 = ["Sơn", 5, 8, 6]
nguoi7 = ["Khang", 8, 7, 9]
nguoi8 = ["Linh", 5, 5, 4]
nguoi9 = ["Minh", 8, 10, 8]
nguoi10 = ["Nhã", 8, 8, 7]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
df = pd.DataFrame(ds, columns = tieude)
df ["Điểm tổng kết:"] = (df["Điểm chuyên cần:"]*0.2 + df["Điểm giữa kỳ:"]*0.3 + df["Điểm cuối kỳ:"]*0.5)
def xeploai(dtk):
  if dtk >= 8.5:
    return "Giỏi"
  elif 7.0 <= dtk < 8.5:
    return "Khá"
  elif 5.0 <= dtk < 7.0:
    return "Trung bình"
  else:
    return "Yếu"
df["Xếp loại:"] = df ["Điểm tổng kết:"].apply(xeploai)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.header("Bảng điểm sinh viên")
st.dataframe(df.style.format({"Điểm tổng kết:": "{:.1f}"}), hide_index = True)
st.header("Thống kê")
diemtb = df["Điểm tổng kết:"].mean()
st.write("Điểm tổng kết trung bình của lớp:", round(diemtb, 2))
max = df["Điểm tổng kết:"].max()
max_ten = df[df["Điểm tổng kết:"] == max]["Họ và tên:"].tolist()
st.write("Sinh viên có điểm tổng kết cao nhất:", ", " .join(max_ten),", Điểm:", max)
min = df["Điểm tổng kết:"].min()
min_ten = df[df["Điểm tổng kết:"] == min]["Họ và tên:"].tolist()
st.write("Sinh viên có điểm tổng kết thấp nhất:", ", " .join(min_ten),", Điểm:", min)
sv_dat = (df["Điểm tổng kết:"] >= 5).sum()
st.write("Số sinh viên Đạt:", sv_dat)
st.header("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên", df["Họ và tên:"])
sv = df[df['Họ và tên:'] == ten_sv].iloc[0]
st.write("Họ và tên:", sv["Họ và tên:"])
st.write("Điểm chuyên cần:", sv["Điểm chuyên cần:"])
st.write("Điểm giữa kỳ:", sv["Điểm giữa kỳ:"])
st.write("Điểm cuối kỳ:", sv["Điểm cuối kỳ:"])
st.write("Điểm tổng kết:", sv["Điểm tổng kết:"])
st.write("Xếp loại:", sv["Xếp loại:"])
st.header("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ và tên:"], df["Điểm tổng kết:"])
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation = 45)
st.pyplot(fig)
st.write("*****************")
st.caption("Người thực hiện: Nguyễn Vân An")
st.caption("MSSV: 082308003700")
