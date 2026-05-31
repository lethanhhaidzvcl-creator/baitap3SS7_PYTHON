raw_data = "emp-001, nguyen van a, it, 098.123.4567 ; emp-002, Tran thi b, hr, 091234abcd ; emp-003, le van c, marketing, 0901112222"

# Hàm phụ trợ để xử lý và chuẩn hóa dữ liệu
def parse_and_clean_data(data_string):
    employees = []
    if not data_string:
        return employees
        
    # Tách từng nhân viên bằng dấu ';'
    emp_list = data_string.split(';')
    
    for emp in emp_list:
        # Tách từng trường thông tin bằng dấu ','
        fields = emp.split(',')
        if len(fields) == 4:
            # 1. Chuẩn hóa ID (Viết hoa toàn bộ, xóa khoảng trắng thừa)
            emp_id = fields[0].strip().upper()
            
            # 2. Chuẩn hóa Họ tên (Viết hoa chữ cái đầu mỗi từ)
            name = fields[1].strip().title()
            
            # 3. Chuẩn hóa Phòng ban (Viết hoa toàn bộ)
            dept = fields[2].strip().upper()
            
            # 4. Chuẩn hóa Số điện thoại
            phone = fields[3].strip()
            # Bẫy 1: Xóa dấu '.' trước khi kiểm tra
            phone = phone.replace('.', '')
            
            # Kiểm tra xem có hoàn toàn là chữ số không
            if phone.isdigit():
                # Hợp lệ: Che 6 số đầu bằng dấu *
                if len(phone) >= 6:
                    phone = "******" + phone[6:]
                else:
                    phone = "******" # Xử lý dự phòng nếu số quá ngắn
            else:
                # Không hợp lệ: Chứa ký tự khác ngoài số
                phone = "Invalid Format"
                
            # Lưu vào danh sách dưới dạng Dictionary
            employees.append({
                'id': emp_id,
                'name': name,
                'dept': dept,
                'phone': phone
            })
            
    return employees

# Chuẩn bị sẵn dữ liệu đã chuẩn hóa để dùng cho Chức năng 2 & 3
cleaned_employees = parse_and_clean_data(raw_data)

# ==========================================
# MENU ĐIỀU HƯỚNG CHÍNH
# ==========================================
while True:
    print("\n" + "="*35)
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("="*35)
    
    # Bẫy 3: Xử lý lỗi nhập sai format menu (nhập chữ hoặc ngoài phạm vi)
    choice_input = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    if not choice_input.isdigit():
        print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_input)
    
    if choice < 1 or choice > 4:
        print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    # --- CHỨC NĂNG 1: HIỂN THỊ DỮ LIỆU GỐC ---
    if choice == 1:
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    # --- CHỨC NĂNG 2: CHUẨN HÓA & IN BÁO CÁO ---
    elif choice == 2:
        print("\n--- BÁO CÁO DỮ LIỆU NHÂN SỰ ---")
        # In header của bảng, căn lề bằng F-string
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'PHÒNG BAN':<10} | {'SỐ ĐIỆN THOẠI':<15}")
        print("-" * 65)
    for emp in cleaned_employees:
            print(f"{emp['id']:<10} | {emp['name']:<20} | {emp['dept']:<10} | {emp['phone']:<15}")

    # --- CHỨC NĂNG 3: TÌM KIẾM NHÂN VIÊN ---
    elif choice == 3:
        search_id = input("\nNhập mã nhân viên cần tìm: ")
        
        # Bẫy 2: Tự động xóa khoảng trắng thừa và chuyển thành chữ hoa
        search_id_cleaned = search_id.strip().upper()
        
        found = False
        for emp in cleaned_employees:
            if emp['id'] == search_id_cleaned:
                print("\n--- THÔNG TIN NHÂN VIÊN ---")
                print(f"ID           : {emp['id']}")
                print(f"Họ và Tên    : {emp['name']}")
                print(f"Phòng Ban    : {emp['dept']}")
                print(f"Số Điện Thoại: {emp['phone']}")
                found = True
                break
                
        if not found:
            print(f"Không tìm thấy nhân viên với ID: '{search_id}'")

    # --- CHỨC NĂNG 4: THOÁT CHƯƠNG TRÌNH ---
    elif choice == 4:
        print("Thoát chương trình. Tạm biệt!")
        break
