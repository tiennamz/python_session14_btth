grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def find_student_by_id(id_input, student_list):
    if not student_list:
        print("Danh sách đang trống!!!!")
        return False
    for index, stu in enumerate(student_list):
        if stu['id'] == id_input:
            return index

    return False

def input_score(score):
    try:
        val = float(score)
        if val < 0 or val > 10:
            print("Điểm phải nằm trong khoảng từ 0 đến 10")
            return False
        return True
    except ValueError:
        print("Hãy nhập số hợp lệ cho điểm")
        return False

'''
*** Chức năng 1: Xem bảng điểm học sinh
*** Yêu cầu: Hàm display_grades(book) in ra toàn bộ dữ liệu dưới dạng bảng. Quá trình in tự động tính Điểm Trung Bình.
'''
def display_grades(book):
    if not book:
        print("Danh sách trống")
        return
    
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<5} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<4}")
    print("-" * 71)
    
    for student in book:
        math_score = student['info'][0]
        english_score = student['info'][1]
        avg = (math_score + english_score) / 2
        print(f"{student['id']:<5} | {student['name']:<20} | {math_score:<9.1f} | {english_score:<8.1f} | {avg:<4.2f}")
    
    print("-" * 71)

'''
*** Chức năng 2: Thêm hồ sơ học sinh mới
*** Yêu cầu: Hàm add_student(book) cho phép người dùng nhập ID, Tên, Điểm Toán và Điểm Anh. Mã ID không được trùng.
'''
def add_student(book):
    id_input = input("Nhập mã học sinh mới: ").strip()
    
    if find_student_by_id(id_input, book) is not False:
        print(f"Lỗi: Mã học sinh {id_input} đã tồn tại! Vui lòng nhập mã khác.")
        return 
        
    name_input = input("Nhập tên học sinh: ").strip()
    
    math_input = input("Nhập điểm Toán: ")
    if input_score(math_input) == False:
        return
        
    english_input = input("Nhập điểm Anh: ")
    if input_score(english_input) == False:
        return
        
    new_student = {
        "id": id_input,
        "name": name_input,
        "info": (float(math_input), float(english_input))
    }
    
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {id_input} vào hệ thống!")

'''
*** Chức năng 3: Cập nhật điểm số
*** Yêu cầu: Hàm update_scores(book). Lập trình viên phải ghi đè bằng một Tuple hoàn toàn mới.
'''
def update_scores(book):
    id_input = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    if find_student_by_id(id_input, book) is False:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {id_input}!!")
        return 
        
    index = find_student_by_id(id_input, book)
    
    math_input = input("Nhập điểm Toán mới: ")
    if input_score(math_input) == False:
        return
        
    english_input = input("Nhập điểm Anh mới: ")
    if input_score(english_input) == False:
        return
        
    book[index]['info'] = (float(math_input), float(english_input))
    print(f"Thành công: Đã cập nhật điểm cho học sinh {id_input}!")

'''
*** Chức năng 4: Xóa hồ sơ học sinh
*** Yêu cầu: Hàm delete_student(book). Hệ thống duyệt và xóa dictionary chứa ID đó.
'''
def delete_student(book):
    id_input = input("Nhập mã học sinh cần xóa: ").strip()
    
    if find_student_by_id(id_input, book) is False:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {id_input}!!")
        return 
        
    index = find_student_by_id(id_input, book)
    del book[index]
    print(f"Thành công: Đã xóa hồ sơ học sinh {id_input} khỏi hệ thống!")

'''
*** Hàm main() chỉ dùng để hiển thị Menu và gọi các hàm chức năng.
'''

while True:
        choice = input('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): ''').strip()
        
        match choice:
            case '1':
                display_grades(grade_book)
            case '2':
                add_student(grade_book)
            case '3':
                update_scores(grade_book)
            case '4':
                delete_student(grade_book)
            case '5':
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lỗi cú pháp")

