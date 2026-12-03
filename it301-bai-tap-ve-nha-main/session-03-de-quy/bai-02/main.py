from kho_sach import (
    add_book,
    find_book,
    format_vnd,
    make_books,
    restock_book,
    sell_book,
    top_books,
    total_stats,
)


def print_menu():
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def parse_positive_int(raw_value, error_message):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError(error_message)
    value = int(text)
    if value <= 0:
        raise ValueError(error_message)
    return value


def main():
    books = make_books()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, book in enumerate(books, start=1):
                print(
                    f"{index}. {book[0]} | {book[1]} | tồn {book[2]} | {format_vnd(book[3])}"
                )
            total_titles, total_copies, total_value = total_stats(books)
            print(
                f"Tổng: {total_titles} đầu sách, {total_copies} cuốn, trị giá {format_vnd(total_value)}"
            )

        elif choice == "2":
            raw_id = input("Mã sách: ")
            clean_id = raw_id.strip().upper()
            existing_book = find_book(books, clean_id)

            if existing_book is not None:
                print(f"Mã đã có: {existing_book[1]} (tồn {existing_book[2]}).")
                raw_qty = input("Số lượng nhập thêm: ")
                try:
                    qty = parse_positive_int(raw_qty, "Số lượng phải là số nguyên dương")
                    updated = restock_book(books, clean_id, qty)
                    print(f"Đã cộng thêm sách. Tồn mới: {updated[2]}.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                title = input("Tên sách: ")
                raw_price = input("Giá bán (đồng): ")
                raw_qty = input("Số lượng nhập: ")
                try:
                    price = parse_positive_int(raw_price, "Giá bán phải là số nguyên dương")
                    qty = parse_positive_int(raw_qty, "Số lượng phải là số nguyên dương")
                    added = add_book(books, clean_id, title, price, qty)
                    print(
                        f"Đã thêm sách mới {added[0]}. Kho có {len(books)} đầu sách."
                    )
                except ValueError as err:
                    print(f"Lỗi: {err}")

        elif choice == "3":
            raw_id = input("Mã sách: ")
            raw_qty = input("Số lượng bán: ")
            try:
                clean_id = raw_id.strip().upper()
                if find_book(books, clean_id) is None:
                    raise ValueError(f"Mã sách {clean_id} không có trong kho")
                qty = parse_positive_int(raw_qty, "Số lượng phải là số nguyên dương")
                updated = sell_book(books, clean_id, qty)
                print(f"Đã bán {qty} cuốn. Còn lại: {updated[2]} cuốn.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("Top 3 sách tồn nhiều nhất:")
            top_list = top_books(books, 3)
            for index, book in enumerate(top_list, start=1):
                print(
                    f"{index}. {book[0]} | {book[1]} | tồn {book[2]} | {format_vnd(book[3])}"
                )

        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()