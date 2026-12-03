from don_hang import (
    add_order,
    count_by_district,
    find_order,
    format_vnd,
    make_orders,
    total_cod,
)


def print_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def parse_non_negative_int(raw_value):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    return int(text)


def main():
    orders = make_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, order in enumerate(orders, start=1):
                print(
                    f"{index}. {order[0]} | {order[1]} | {order[2]} | {format_vnd(order[3])}"
                )
            total = total_cod(orders)
            print(f"Tổng: {len(orders)} đơn, thu hộ {format_vnd(total)}")

        elif choice == "2":
            order_id = input("Nhập mã đơn: ")
            receiver = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            raw_cod = input("Nhập tiền thu hộ: ")

            try:
                cod_amount = parse_non_negative_int(raw_cod)
                added = add_order(orders, order_id, receiver, district, cod_amount)
                print(f"Đã thêm đơn {added[0]}. Hiện có {len(orders)} đơn.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            raw_id = input("Nhập mã đơn: ")
            clean_id = raw_id.strip().upper()
            found_order, comparisons = find_order(orders, clean_id)

            if found_order is not None:
                print(
                    f"Tìm thấy: {found_order[0]} | {found_order[1]} | {found_order[2]} | "
                    f"{format_vnd(found_order[3])} (đã so sánh {comparisons} mã)."
                )
            else:
                print(f"Không tìm thấy đơn {clean_id} (đã so sánh {comparisons} mã).")

        elif choice == "4":
            district = input("Nhập tên quận: ").strip()
            count = count_by_district(orders, district)
            print(f"Quận {district} có {count} đơn.")

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()