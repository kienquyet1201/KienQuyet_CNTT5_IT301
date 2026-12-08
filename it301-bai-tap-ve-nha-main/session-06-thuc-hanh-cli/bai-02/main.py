from ghe_cgv import (
    book,
    cancel,
    find_block,
    free_count,
    make_sample_hall,
    render,
)


def parse_group_size(raw_text):
    text = raw_text.strip()
    if not text or not text.isdigit():
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    value = int(text)
    if value < 1 or value > 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    return value


def print_menu():
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    hall = make_sample_hall()
    total_seats = len(hall) * len(hall[0]) if hall else 0

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            print(f"Còn trống {free_count(hall)}/{total_seats} ghế")

        elif choice == "2":
            raw_seat = input("Ghế cần đặt: ")
            try:
                booked_seat = book(hall, raw_seat)
                print(f"Đã đặt ghế {booked_seat}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            raw_seat = input("Ghế cần hủy: ")
            try:
                canceled_seat = cancel(hall, raw_seat)
                print(f"Đã hủy ghế {canceled_seat}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            raw_k = input("Số người: ")
            try:
                k = parse_group_size(raw_k)
                result = find_block(hall, k)
                if result is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {result[0]} đến {result[1]}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            print("Cảm ơn đã sử dụng hệ thống CGV. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()