# Cấu trúc dữ liệu khởi tạo mẫu (Mock Data)
grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)},
]


# --- Chức năng 1: Xem bảng điểm học sinh ---
def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}"
    )
    print("-" * 71)

    for student in book:
        sv_id = student["id"]
        name = student["name"]
        math, english = student["info"]
        avg = (math + english) / 2

        # In định dạng căn lề theo cột cho chuẩn đề bài
        print(f"{sv_id:<6} | {name:<20} | {math:<9.1f} | {english:<8.1f} | {avg:<5.2f}")
    print("-" * 71)


# --- Chức năng 2: Thêm hồ sơ học sinh mới ---
def add_student(book):
    while True:
        sv_id = input("Nhập mã học sinh mới: ").strip()

        # Kiểm tra trùng ID
        id_exists = False
        for student in book:
            if student["id"] == sv_id:
                id_exists = True
                break

        if id_exists:
            print(f"Lỗi: Mã học sinh {sv_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break  # ID chưa tồn tại, hợp lệ để đi tiếp

    name = input("Nhập tên học sinh: ").strip()
    math = float(input("Nhập điểm Toán: "))
    english = float(input("Nhập điểm Anh: "))

    # Tạo tuple điểm số và thêm dictionary mới vào list
    new_student = {"id": sv_id, "name": name, "info": (math, english)}
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {sv_id} vào hệ thống!")


# --- Chức năng 3: Cập nhật điểm số ---
def update_scores(book):
    sv_id = input("Nhập mã học sinh cần cập nhật: ").strip()

    student_to_update = None
    for student in book:
        if student["id"] == sv_id:
            student_to_update = student
            break

    if student_to_update is None:
        print(f"Lỗi: Không tìm thấy học sinh có mã {sv_id}!")
        return

    new_math = float(input("Nhập điểm Toán mới: "))
    new_english = float(input("Nhập điểm Anh mới: "))

    # Ghi đè hoàn toàn bằng một tuple mới (vì tuple không cho sửa trực tiếp từng phần tử)
    student_to_update["info"] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {sv_id}!")


# --- Chức năng 4: Xóa hồ sơ học sinh ---
def delete_student(book):
    sv_id = input("Nhập mã học sinh cần xóa: ").strip()

    for i in range(len(book)):
        if book[i]["id"] == sv_id:
            book.pop(i)  # Xóa dictionary khỏi list bằng chỉ mục i
            print(f"Thành công: Đã xóa hồ sơ học sinh {sv_id} khỏi hệ thống!")
            return

    print(f"Lỗi: Không tìm thấy mã học sinh {sv_id} để xóa.")


# --- Vòng lặp điều khiển chính ---
while True:
    choice = input("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): """)

    match choice:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)
        case "5":
            print("Thoát chương trình. Hẹn gặp lại!")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại (1-5).")
