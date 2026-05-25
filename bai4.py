# Input:
#  num_input: Số lượng phiếu đăng ký người dùng nhập vào.
# raw_data: Chuỗi dữ liệu thô của từng học viên chứa 4 thông tin được ngăn cách bằng ký tự |.

# Output:
# Cảnh báo lỗi nếu vi phạm các bẫy dữ liệu.
# Bảng thông tin "Phiếu đăng ký đã chuẩn hóa" kèm theo confirmation_code được tạo tự động.

# Giải pháp
# Kiểm tra số nguyên: Dùng phương thức .isdigit() để kiểm tra chuỗi num_input. Nếu không phải là số, gán bằng 0 để chặn ngay từ vòng gửi xe
# Dùng .split('|') để tách mảng, kiểm tra len() != 4 để chặn bẫy thiếu dữ liệu.
# Dùng .strip() dọn khoảng trắng, .title() cho Tên và Khóa học, .upper() cho Mã học viên, .lower() cho Email
# Dùng hàm len() kiểm tra độ dài Mã học viên.
# Dùng phương thức not in để kiểm tra email không hợp lệ 

# Luồng
# Nhập chuỗi num_input
# NẾU num_input chỉ chứa các chữ số:
#     num_registrations = ép kiểu num_input sang số nguyên 
# NGƯỢC LẠI:
#     num_registrations = 0

# NẾU num_registrations <= 0:
#     In "Số lượng phiếu không hợp lệ"
# NGƯỢC LẠI:
#     VỚI MỖI i TỪ 0 ĐẾN num_registrations - 1:
#         Nhập chuỗi raw_data
#         Tách raw_data bằng "|" thành danh sách parts
        
#         NẾU số lượng phần tử trong parts khác 4:
#             In lỗi dữ liệu và bỏ qua 
            
#         Gán biến và làm sạch:
#             student_name = parts[0] (bỏ khoảng trắng, viết hoa chữ đầu)
#             course_name = parts[1] (bỏ khoảng trắng, viết hoa chữ đầu)
#             student_code = parts[2] (bỏ khoảng trắng, viết hoa toàn bộ)
#             email = parts[3] (bỏ khoảng trắng, viết thường toàn bộ)
            
#         NẾU độ dài student_code < 5:
#             In lỗi mã học viên và bỏ qua 
            
#         NẾU "@" not in email:
#             In lỗi email và bỏ qua 
            
#         formatted_course = Tách course_name rồi nối lại bằng "-" và viết hoa
#         confirmation_code = student_code + "_" + formatted_course
        
#         In Báo cáo chuẩn hóa

num_input = input("Nhập số lượng phiếu đăng ký: ").strip()

if num_input.isdigit():
    num_registrations = int(num_input)
else:
    num_registrations = 0

if num_registrations <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(num_registrations):
        raw_data = input(f"Nhập dữ liệu đăng ký phiếu thứ {i + 1}: ")
        
        parts = raw_data.split('|')
    
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
            
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()
        
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
            
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        formatted_course = "-".join(course_name.split()).upper()
        confirmation_code = f"{student_code}_{formatted_course}"
        
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")