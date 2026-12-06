from tich_diem import (
    add_bill,
    count_big,
    format_vnd,
    largest,
    make_bills,
    tier,
    total_points,
)


def print_menu():
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def parse_bill_amount(raw_value):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    value = int(text)
    if value < 1000 or value > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    return value


def parse_positive_int(raw_value, error_message):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError(error_message)
    value = int(text)
    if value <= 0:
        raise ValueError(error_message)
    return value


def main():
    bills = make_bills()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not bills:
                print("Chưa có hóa đơn nào.")
                continue
            for index, amount in enumerate(bills, start=1):
                print(f"{index}. {format_vnd(amount)}")
            points = total_points(bills)
            print(f"Điểm: {points} - Hạng: {tier(points)}")

        elif choice == "2":
            raw_amount = input("Số tiền hóa đơn (đồng): ")
            try:
                amount = parse_bill_amount(raw_amount)
                new_points = add_bill(bills, amount)
                print(f"Đã thêm hóa đơn {format_vnd(amount)}. Điểm mới: {new_points}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            raw_threshold = input("Ngưỡng (đồng): ")
            try:
                threshold = parse_positive_int(
                    raw_threshold, "Ngưỡng phải là số nguyên dương"
                )
                count = count_big(bills, threshold)
                print(f"Có {count} hóa đơn từ {format_vnd(threshold)} trở lên.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            max_bill = largest(bills)
            if max_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {format_vnd(max_bill)}")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()