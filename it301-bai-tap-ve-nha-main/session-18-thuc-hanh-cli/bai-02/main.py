"""Chương trình menu dòng lệnh bảng giá khuyến mãi Co.opmart. Chạy: python main.py"""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Sữa tươi 1L - 32000 đ"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print()
            return

        if choice == "1":
            show_rows(merge_sort_items(items))
        elif choice == "2":
            try:
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
                added_name = add_item(items, name, price_text)
                print("Đã thêm " + added_name)
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print()
                return
        elif choice == "3":
            try:
                name = input("Tên sản phẩm cần đổi giá: ")
                price_text = input("Giá mới (đồng): ")
                item_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (item_name, old_price, new_price))
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print()
                return
        elif choice == "4":
            try:
                count_text = input("Số sản phẩm muốn xem: ")
                show_rows(cheapest(items, count_text))
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print()
                return
        elif choice == "5":
            print("Đang có %d sản phẩm. Tạm biệt!" % len(items))
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
