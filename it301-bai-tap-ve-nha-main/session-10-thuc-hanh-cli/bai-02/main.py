"""Chương trình giao diện dòng lệnh Mobifone Call Queue CLI."""

from tong_dai import answer, incoming, make_queue, waiting


def print_menu():
    """In danh sách chức năng của tổng đài Mobifone 9090."""
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính của tổng đài, xử lý mọi lỗi nhập liệu mà không dừng đột ngột."""
    queue = make_queue()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Duyệt các cuộc gọi đang chờ để in theo thứ tự từ đầu đến cuối hàng
            calls = waiting(queue)
            for idx, (code, phone) in enumerate(calls, start=1):
                print(f"{idx}. {code} | {phone}")
            print(f"Đang chờ: {queue.size()} cuộc gọi")

        elif choice == "2":
            # Tiếp nhận cuộc gọi mới và kiểm tra hợp lệ/trùng số đang chờ
            phone_text = input("Số điện thoại: ")
            try:
                code, phone = incoming(queue, phone_text)
                print(f"Đã xếp {code} ({phone}), vị trí {queue.size()}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            # Nhận cuộc gọi đầu hàng nếu đang có cuộc gọi chờ
            try:
                code, phone = answer(queue)
                print(f"Đang nghe {code} ({phone}).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            # Xem trước cuộc gọi đầu hàng mà không gỡ khỏi hàng chờ
            try:
                code, phone = queue.peek()
                print(f"Tiếp theo: {code} ({phone})")
            except IndexError:
                print("Lỗi: Không có cuộc gọi đang chờ")

        elif choice == "5":
            print("Đã đóng ca trực tổng đài 9090. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
