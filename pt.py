"""
Input thôma_bn (str), nhiet_do (str → cần float), nhip_tim (str → cần int)OutputThông tin bệnh nhân + xác nhận kiểu <class 'float'> và <class 'int'>
So sánh 2 giải pháp ép kiểu:
Tiêu chíGiải pháp 1 – Ép kiểu thẳng trong input()Giải pháp 2 – Lưu str rồi ép kiểu sauSố biến dùng1 biến / trường2 biến / trườngĐộ ngắn gọn✅ Ngắn hơn❌ Dài hơnKhả năng debug❌ Khó kiểm tra giá trị thô✅ Dễ, còn giữ giá trị gốcVí dụnhiet_do = float(input(...))raw = input(...); nhiet_do = float(raw)
"""

print("---- HỆ THỐNG ĐIỀU DƯỠNG NHẬP CHỈ SỐ SINH TỒN ----")

ma_bn    = input("Mã bệnh nhân       : ")
nhiet_do = float(input("Nhiệt độ cơ thể (°C) : "))  # ép kiểu → float
nhip_tim = int(input("Nhịp tim (nhịp/phút) : "))    # ép kiểu → int

print("\n---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
print(f"🔵 Bệnh nhân: {ma_bn}")
print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print(f"  ➡ Kiểu dữ liệu hệ thống ghi nhận: {type(nhiet_do)}")
print(f"Nhịp tim: {nhip_tim} nhịp/phút")
print(f"  ➡ Kiểu dữ liệu hệ thống ghi nhận: {type(nhip_tim)}")
print("--------------------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")