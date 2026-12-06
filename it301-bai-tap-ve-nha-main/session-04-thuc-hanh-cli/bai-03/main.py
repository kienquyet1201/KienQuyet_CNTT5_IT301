from van_don import (
    clean,
    compute_check_digit,
    invalid_codes,
    is_valid_format,
    luhn_sum,
    make_parcels,
    receive,
)


def print_menu():
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def main():
    parcels = make_parcels()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
            sub_choice = input("Chọn: ").strip()

            if sub_choice == "1":
                raw_code = input("Mã vận đơn: ")
                cleaned_code = clean(raw_code)
                if not is_valid_format(cleaned_code):
                    print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
                elif luhn_sum(cleaned_code[2:], False) % 10 == 0:
                    print(f"Mã {cleaned_code} hợp lệ.")
                else:
                    print(f"Mã {cleaned_code} sai chữ số kiểm tra.")

            elif sub_choice == "2":
                raw_digits = input("9 chữ số đầu: ")
                try:
                    cleaned_digits = clean(raw_digits)
                    check_digit = compute_check_digit(cleaned_digits)
                    print(f"Mã đầy đủ: JT{cleaned_digits}{check_digit}")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            raw_code = input("Mã vận đơn: ")
            receiver = input("Người nhận: ")
            try:
                added = receive(parcels, raw_code, receiver)
                print(f"Đã nhận đơn {added[0]} cho {added[1]}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            raw_batch = input("Nhập các mã cách nhau bởi dấu phẩy: ").strip()
            if not raw_batch:
                codes = []
            else:
                codes = [item.strip() for item in raw_batch.split(",") if item.strip()]

            bad_codes = invalid_codes(codes)
            valid_count = len(codes) - len(bad_codes)
            print(f"Hợp lệ {valid_count}/{len(codes)} mã.")
            if bad_codes:
                print("Mã sai:", ", ".join(bad_codes))

        elif choice == "4":
            if not parcels:
                print("Chưa có đơn nào.")
            else:
                for index, parcel in enumerate(parcels, start=1):
                    print(f"{index}. {parcel[0]} | {parcel[1]}")
                print(f"Tổng: {len(parcels)} đơn.")

        elif choice == "5":
            print("Đã đóng ca làm việc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()