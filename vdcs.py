# Input:
#   number_of_registration_forms: int
#   infor_input: str
# Output:
#   Thông báo không hợp lệ: str
#   Phiếu đăng ký: str

# Hàm sử dụng: strip(), title(), upper(), lower(), replace(), find(), split()

number_of_registration_forms = int(input('Nhập số lượng phiếu đăng ký: '))
if number_of_registration_forms <= 0:
    print('Số lượng phiếu đăng ký không hợp lệ')
for i in range(number_of_registration_forms):
    infor_input = input('Nhập thông tin theo định dạng "Họ tên học viên | Tên khóa học | Mã học viên | Email": ')
    infor_list = infor_input.split('|')
    if len(infor_list) != 4:
        print('Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này')
        continue
    elif infor_list[3].find('@') == -1:
        print('Email không hợp lệ. Bỏ qua phiếu này')
        continue
    elif len(infor_list[2]) < 5:
        print('Mã học viên không hợp lệ. Bỏ qua phiếu này')
        continue
    full_name = infor_list[0].strip().title()
    course_name = infor_list[1].strip().title()
    stu_id = infor_list[2].strip().upper()
    email = infor_list[3].strip().lower()
    verification_code = stu_id + '_' + course_name.upper().replace(' ', '-')
    print(f'''
===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====
Học viên: {full_name}
Khóa học: {course_name}
Mã học viên: {stu_id}
Email: {email}
Mã xác nhận: {verification_code}
    ''')