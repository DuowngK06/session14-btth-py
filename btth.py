grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print('\n--- BẢNG ĐIỂM HỌC SINH ---')
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB'}")
    print('-' * 70)
    for student in book:
        toan, anh = student["info"]
        dtb = (toan + anh) / 2
        print(f"{student['id']:<6} | {student['name']:<20} | {toan:<9} | {anh:<8} | {dtb:.2f}")
    print('-' * 70)

def add_student(book):
   input_id = input('Nhap ma sinh vien')
   for student in book:
      if input_id == student['id']:
         check = True
         print('Ma sinh vien da ton tai')
         break
      if not check:
         break
      input_name = input('Nhap ten sinh vien')
      input_math = float('Nhap diem toan')
      input_eng =  float('Nhap diem anh')
      book.appen({
         "stt":book [len{book} - 1] ['id'] +1
         "id": input_id,
         "name": input_name,
          "info": (input_name, input_eng)

      })
def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    found_student = None
    for student in book:
        if student["id"] == student_id:
            found_student = student
            break
            
    if found_student is None:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")
        return

    new_math_str = input("Nhập điểm Toán mới: ")
    new_english_str = input("Nhập điểm Anh mới: ")

    found_student["info"] = (float(new_math_str), float(new_english_str))
    print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")


def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    
    for student in book:
        if student["id"] == student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
            
    print(f"Lỗi: Không tìm thấy học sinh có mã {student_id} để xóa!")

      
while True:
    choice = input('''=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):''')
    match choice:
     case'1':
       display_grades(grade_book)
     case'2':
        add_student(grade_book)
     case'3':
          update_scores(grade_book)
    case'4':
           delete_student(grade_book)
    case'6':
    print('Thoat chuong trinh')
    break
    case'_':
    print('lua chon khong hop le')
    break