"""Chương trình CLI nút Quay lại, Tiến tới của ứng dụng đọc báo VnExpress."""

from doc_bao import Reader, go_back, go_forward, history, visit

MENU = """===== VNEXPRESS - ĐỌC BÁO =====
1. Xem bài đang đọc
2. Mở bài
3. Quay lại
4. Tiến tới
5. Xem lịch sử
6. Thoát"""


def format_list(items):
    """Định dạng danh sách mã bài; rỗng trả về (trống)."""
    return ", ".join(items) if items else "(trống)"


def main():
    """Vòng lặp menu chính của ứng dụng đọc báo, xử lý an toàn mọi tình huống nhập sai."""
    reader = Reader()
    print(MENU)

    while True:
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")

        elif choice == "2":
            code_input = input("Mã bài: ")
            try:
                current_code = visit(reader, code_input)
                print(f"Đang đọc: {current_code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            try:
                current_code = go_back(reader)
                print(f"Đang đọc: {current_code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            try:
                current_code = go_forward(reader)
                print(f"Đang đọc: {current_code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            print("1. Quay lại  2. Tiến tới")
            sub_choice = input("Chọn: ").strip()
            if sub_choice == "1":
                print("Quay lại:", format_list(history(reader, "back")))
            elif sub_choice == "2":
                print("Tiến tới:", format_list(history(reader, "forward")))
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        print()
        print(MENU)


if __name__ == "__main__":
    main()
