grade_book = [
{"id": "SV01", "name": "Nguyn Văn A", "info": (8.5, 7.0)},
{"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def score_std(grade_book):
    for std in grade_book:
        print(f"Họ tên: {std['name']} - Điểm toán: {std['info'][0]} - Điểm văn: {std['info'][1]}")
def add_student(grade_book, id, name, math_score, literature_score):
    for std in grade_book:
        if std['id'] == id:
            print("ID đã tồn tại. Không thể thêm học sinh mới.")
            return
    new_student = {"id": id, "name": name, "info": (math_score, literature_score)}
    grade_book.append(new_student)

def update_score(grade_book, id, math_score=None, literature_score=None):
    for std in grade_book:
        if std['id'] == id:
            if math_score is not None:
                std['info'] = (math_score, std['info'][1])
            if literature_score is not None:
                std['info'] = (std['info'][0], literature_score)
            return
    print("Không tìm thấy học sinh với ID đã cho.")
def delete_student(grade_book, id):
    for i, std in enumerate(grade_book):
        if std['id'] == id:
            del grade_book[i]
            return
    print("Không tìm thấy học sinh với ID đã cho.")
while True:
    print(""" 
                === HỆ THONG QUẢN LÝ ĐIEM SỐ ===
                1. Xem bảng điểm học sinh
                2. Thêm hồ so học sinh mới
                3. Cập nhật điểm số
                4. Xóa hồ sơ học sinh
                5. Thoat chưong trình
                ================================
                Chọn chức năng (1-5):
 """)
    choice = input("Nhập vào lựa chọn của bạn: ")
    if choice not in ['1', '2', '3', '4', '5']:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
        continue
    if choice == '1':
        score_std(grade_book)
    elif choice == '2':
        id = input("Nhập ID học sinh: ")
        name = input("Nhập họ tên học sinh: ")
        math_score = float(input("Nhập điểm toán: "))
        literature_score = float(input("Nhập điểm văn: "))
        add_student(grade_book, id, name, math_score, literature_score)
    elif choice == '3':
        id = input("Nhập ID học sinh cần cập nhật điểm: ")
        math_score = input("Nhập điểm toán mới (để trống nếu không cập nhật): ")
        literature_score = input("Nhập điểm văn mới (để trống nếu không cập nhật): ")
        math_score = float(math_score) if math_score else None
        literature_score = float(literature_score) if literature_score else None
        update_score(grade_book, id, math_score, literature_score)
    elif choice == '4':
        id = input("Nhập ID học sinh cần xóa: ")
        delete_student(grade_book, id)
    elif choice == '5':
        print("Thoát chương trình. Hẹn gặp lại!")
        break