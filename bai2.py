print(" --- HỆ THỐNG NHẬP CHI SỐ SINH TỔN --- ")
name_patient = input("Nhập tên bệnh nhãn : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print(" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print("Bệnh nhan : ", name_patient)
print("Cần nặng dã nhập : ", weight)

# Trưong nhom IT viet them dong nay de kiem tra dữ liệu cua can nang
print("CẢNH BÁO - Kieu dữ Liệu dang lưu Là : ", type(weight))

# Hàm input sẽ luôn tự nhận dữ liệu đầu vào là string .
