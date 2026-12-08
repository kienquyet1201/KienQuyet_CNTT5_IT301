from don_thuoc import (
    add_order,
    clean_orders,
    format_vnd,
    make_sample_orders,
    summarize_orders,
)


def print_menu():
    print("===== PHARMACITY - QUẢN LÝ ĐƠN ONLINE =====")
    print("1. Xem danh sách đơn")
    print("2. Thêm đơn mới")
    print("3. Dọn danh sách đơn (lọc đơn hủy & trùng mã)")
    print("4. Thống kê đơn thuốc")
    print("5. Thoát")


def main():
    orders = make_sample_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not orders:
                print("Danh sách đơn hiện đang trống.")
            else:
                for idx, order in enumerate(orders, start=1):
                    print(f"{idx}. {order[0]} | {order[1]} | {format_vnd(order[2])}")
                print(f"Tổng cộng: {len(orders)} đơn.")

        elif choice == "2":
            code = input("Mã đơn: ")
            status = input("Trạng thái (MOI/HUY): ")
            amount = input("Số tiền (đồng): ")
            try:
                created = add_order(orders, code, status, amount)
                print(
                    f"Đã thêm đơn {created[0]} ({created[1]} - {format_vnd(created[2])})."
                )
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            removed, remaining = clean_orders(orders)
            print(f"Đã dọn xong: loại bỏ {removed} đơn, còn lại {remaining} đơn hợp lệ.")

        elif choice == "4":
            stats = summarize_orders(orders)
            print(f"Tổng số đơn: {stats['total']}")
            print(f"Đơn MOI: {stats['new_count']} | Đơn HUY: {stats['cancel_count']}")
            print(f"Tổng doanh thu đơn MOI: {format_vnd(stats['total_revenue'])}")
            if stats["duplicates"]:
                print("Mã đơn bị trùng:", ", ".join(stats["duplicates"]))
            else:
                print("Không có mã đơn trùng lặp.")

        elif choice == "5":
            print("Đã đóng hệ thống Pharmacity. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()