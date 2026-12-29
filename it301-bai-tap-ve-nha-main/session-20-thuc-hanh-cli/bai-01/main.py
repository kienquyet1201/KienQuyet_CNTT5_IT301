"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_stock()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu đầu vào bị đóng khi CLI đang chờ.
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            return

        if choice == "1":
            for position, (code, name) in enumerate(items):
                print(f"{position}. {code} | {name}")
        elif choice == "2":
            try:
                code = check_code(input("Mã sản phẩm: "))
                position, checks = find_item(items, code)
                if position is None:
                    print(f"Không có {code} ({checks} lần xét)")
                else:
                    item_code, name = items[position]
                    print(
                        f"Tìm thấy {item_code} | {name} ở vị trí "
                        f"{position} ({checks} lần xét)"
                    )
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                return
        elif choice == "3":
            try:
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                normalized_code, position = add_item(items, code, name)
                print(f"Đã thêm {normalized_code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                return
        elif choice == "4":
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
