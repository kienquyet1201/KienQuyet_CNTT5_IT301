from check_in import (
    check_in_passenger,
    get_first_k,
    get_last_k,
    is_valid_code,
    luggage_stats,
    make_passengers,
    search_early_stop,
    search_linear,
)


def print_menu():
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def parse_positive_int(raw_value, error_message):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError(error_message)
    value = int(text)
    if value <= 0:
        raise ValueError(error_message)
    return value


def parse_luggage(raw_value):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")
    value = int(text)
    if value < 0 or value > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")
    return value


def print_passenger_list(items, start_index=1):
    for index, passenger in enumerate(items, start=start_index):
        print(f"{index}. {passenger[0]} | {passenger[1]} | {passenger[2]} kg")


def main():
    passengers = make_passengers()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Toàn bộ  2. k người đầu  3. k người cuối")
            sub_choice = input("Chọn cách xem: ").strip()

            if sub_choice == "1":
                print_passenger_list(passengers, 1)
                print(f"Tổng: {len(passengers)} hành khách")

            elif sub_choice == "2":
                raw_k = input("Số hành khách: ")
                try:
                    k = parse_positive_int(raw_k, "Số hành khách phải là số nguyên dương")
                    subset = get_first_k(passengers, k)
                    print_passenger_list(subset, 1)
                except ValueError as err:
                    print(f"Lỗi: {err}")

            elif sub_choice == "3":
                raw_k = input("Số hành khách: ")
                try:
                    k = parse_positive_int(raw_k, "Số hành khách phải là số nguyên dương")
                    subset = get_last_k(passengers, k)
                    start_pos = max(1, len(passengers) - len(subset) + 1)
                    print_passenger_list(subset, start_pos)
                except ValueError as err:
                    print(f"Lỗi: {err}")

            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            raw_code = input("Mã đặt chỗ: ")
            full_name = input("Họ tên: ")
            raw_luggage = input("Hành lý ký gửi (kg): ")

            try:
                clean_code = raw_code.strip().upper()
                if not is_valid_code(clean_code):
                    raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
                luggage = parse_luggage(raw_luggage)
                position = check_in_passenger(passengers, clean_code, full_name, luggage)
                print(f"Đã check-in {clean_code} ở vị trí {position}/{len(passengers)}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            print("1. Tìm tuần tự  2. Tìm có dừng sớm")
            sub_choice = input("Chọn cách tìm: ").strip()

            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            raw_code = input("Mã đặt chỗ: ")
            clean_code = raw_code.strip().upper()

            try:
                if sub_choice == "1":
                    found, comparisons = search_linear(passengers, clean_code)
                    label = "Tìm tuần tự"
                else:
                    found, comparisons = search_early_stop(passengers, clean_code)
                    label = "Tìm có dừng sớm"

                if found is not None:
                    print(
                        f"{label}: {found[0]} | {found[1]} | {found[2]} kg (so sánh {comparisons} mã)."
                    )
                else:
                    print(f"{label}: không có {clean_code} (so sánh {comparisons} mã).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            total_kg, over_20 = luggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Hành khách vượt 20 kg: {over_20}.")

        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()