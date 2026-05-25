student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

correct_name = student_name.strip().title()

correct_code = student_code.strip().upper()

correct_email = email.strip().lower()

print("Kết quả đúng cần hiển thị: ")
print(f"Họ và tên: {correct_name}")
print(f"Mã học viên: {correct_code}")
print(f"Email: {correct_email}")

'''
    Với họ và tên: sử dụng strip để xóa khoảng trắng hai đầu + title để tự đông viết hoa sau dấu cách
    Với id: sử dụng strip để xóa khoảng trắng hai đầu + upper để viết hoa tất cả
    Với email: sử dụng strip để xóa khoảng trắng hai đầu + lower để viết thường tất cả

'''

'''
    student_name.strip() không làm thay đổi trực tiếp biến student_name do strip chỉ dùng để xóa khoảng trắng hai đầu dữ liệu, thiếu title để viết hoa sau cách
    student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại do chưa có strip để xóa khoảng trắng 
    student_code.upper() không làm mã học viên chuyển thành chữ hoa, email.lower() không làm email chuyển thành chữ thường do vẫn còn những khoảng trắng ở hai bên dữ liệu
    Muốn các phương thức xử lý chuỗi có hiệu lực, cần xóa khoảng trắng iwr hai bên dữ liệu trước 
'''