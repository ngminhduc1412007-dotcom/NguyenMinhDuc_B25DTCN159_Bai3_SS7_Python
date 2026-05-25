# phân tích 
# input là raw_data tách ra gồm id, tên, sddt, phòng ban
# output 
# 1. hiển thị raw_data dùng print
# 2. báo cáo đc chuẩn hóa dùng print, slpit(), strip(), upper(), lower(),title(),replace(),isdigit()
# 3. nhập id và tim nhân viên dùng print, slpit(), strip(), upper(), lower(),title(),replace(),isdigit()
# 4. thoát dùng print

# pseudo code 
# Bắt đầu
# Khai báo raw_data
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu chọn 1:
#         In raw_data
#     Nếu chọn 2:
#         Tách danh sách nhân viên
#         In tiêu đề bảng
#         Với mỗi nhân viên:
#             Tách từng trường
#             Chuẩn hóa dữ liệu
#             Kiểm tra số điện thoại:
#                 Nếu hợp lệ:
#                     Che 6 số đầu
#                 Ngược lại:
#                     Invalid Format
#             In dữ liệu
#     Nếu chọn 3:
#         Nhập ID cần tìm
#         Chuẩn hóa ID tìm kiếm
#         Duyệt từng nhân viên:
#             Nếu ID trùng:
#                 In thông tin
#                 found = True
#         Nếu không tìm thấy:
#             In thông báo
#     Nếu chọn 4:
#         Thoát chương trình
#     Ngược lại:
#         Báo lỗi lựa chọn
# Kết thúc

# code hoàn chỉnh
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("""
===== HE THONG QUAN LY NHAN SU =====
1. Hien thi chuoi du lieu goc
2. Chuan hoa du lieu va in bao cao
3. Tim kiem nhan vien theo ma ID
4. Thoat chuong trinh
===================================
""")
    choice = input("Nhap lua chon cua ban (1-4): ").strip()
    if choice == "1":
        print(raw_data)
    elif choice == "2":
        employee_list = raw_data.split("|")
        print("===== DANH SACH NHAN VIEN =====")
        for employee in employee_list:
            field = employee.split(";")
            employee_id = field[0].strip().upper()
            employee_name = field[1].strip().lower().title()
            phone = field[2].strip().replace("-", "")
            department = field[3].strip().upper()
            if phone.isdigit():
                new_phone = "******" + phone[-4:]
            else:
                new_phone = "Invalid Format"
            print(f"- ID: {employee_id} | Ten: {employee_name} | SDT: {new_phone} | Phong: {department}")
    elif choice == "3":
        search_id = input("Nhap ma nhan vien can tim: ").strip().upper()
        employee_list = raw_data.split("|")
        found = False
        for employee in employee_list:
            field = employee.split(";")
            employee_id = field[0].strip().upper()
            full_name = field[1].strip().lower().title()
            phone = field[2].strip().replace("-", "")
            department = field[3].strip().upper()
            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            if employee_id == search_id:
                print(f"===== THONG TIN NHAN VIEN =====")
                print(f"ID: {employee_id} | Ho va ten: {full_name} | So dien thoai: {phone} | Phong ban: {department}")
                found = True
                break
        if not found:
            print("Khong tim thay nhan vien")
    elif choice == "4":
        print("Thoat chuong trinh!")
        break
    else:
        print("Lua chon khong hop le!")