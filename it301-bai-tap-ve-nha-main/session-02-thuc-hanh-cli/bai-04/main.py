from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    find_staff,
    make_staff,
    rank_staff,
    remove_staff,
)


def print_menu():
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def parse_positive_int(raw_value, error_message):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError(error_message)
    value = int(text)
    if value <= 0:
        raise ValueError(error_message)
    return value


def print_staff_list(items):
    for index, employee in enumerate(items, start=1):
        print(f"{index}. {employee[0]} | {employee[1]} | {employee[2]} triệu")


def main():
    staff = make_staff()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
            sub_choice = input("Chọn cách xem: ").strip()

            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            if not staff:
                print("Chưa có nhân viên nào.")
                continue

            if sub_choice == "1":
                print_staff_list(staff)
            else:
                ranked = rank_staff(staff)
                print_staff_list(ranked)

        elif choice == "2":
            print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
            sub_choice = input("Chọn thao tác: ").strip()

            if sub_choice == "1":
                raw_id = input("Mã nhân viên: ")
                clean_id = raw_id.strip().upper()
                try:
                    if find_staff(staff, clean_id) is None:
                        raise ValueError(f"Không có nhân viên {clean_id}")
                    raw_amount = input("Doanh số cộng thêm (triệu): ")
                    amount = parse_positive_int(
                        raw_amount, "Doanh số phải là số nguyên dương"
                    )
                    updated = add_sales(staff, clean_id, amount)
                    print(
                        f"Đã cập nhật {updated[0]}: doanh số mới {updated[2]} triệu."
                    )
                except ValueError as err:
                    print(f"Lỗi: {err}")

            elif sub_choice == "2":
                raw_id = input("Mã nhân viên: ")
                clean_id = raw_id.strip().upper()
                try:
                    removed = remove_staff(staff, clean_id)
                    print(f"Đã xóa nhân viên {removed[0]} | {removed[1]}.")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "3":
            if not staff:
                print("Chưa có nhân viên nào.")
                continue

            best_emp, worst_emp = best_and_worst(staff)
            print(f"Cao nhất: {best_emp[0]} | {best_emp[1]} | {best_emp[2]} triệu")
            print(
                f"Thấp nhất: {worst_emp[0]} | {worst_emp[1]} | {worst_emp[2]} triệu"
            )

        elif choice == "4":
            print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
            sub_choice = input("Chọn thống kê: ").strip()

            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            if not staff:
                print("Chưa có nhân viên nào.")
                continue

            if sub_choice == "1":
                raw_kpi = input("Ngưỡng KPI (triệu): ")
                try:
                    kpi = parse_positive_int(
                        raw_kpi, "Ngưỡng KPI phải là số nguyên dương"
                    )
                    passed = count_kpi(staff, kpi)
                    print(f"Đạt KPI {kpi} triệu: {passed}/{len(staff)} nhân viên.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                avg = average_sales(staff)
                formatted_avg = f"{avg:.1f}".replace(".", ",")
                print(f"Doanh số trung bình: {formatted_avg} triệu.")

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()