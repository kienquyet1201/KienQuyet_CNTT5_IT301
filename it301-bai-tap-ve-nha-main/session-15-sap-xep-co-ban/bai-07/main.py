"""Giao dien CLI cho bang gia Bach Hoa Xanh."""

import re

from bang_gia import (
    PRICE_ERROR,
    add_item,
    change_price,
    cheapest_k,
    make_items,
    selection_sort,
)


TITLE = "===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ ====="
MENU = (
    "1. Xem bảng giá (thấp đến cao)",
    "2. Thêm mặt hàng",
    "3. Đổi giá",
    "4. Xem k món rẻ nhất",
    "5. Thoát",
)


def _read_integer(prompt):
    """Doc so nguyen he 10; gia tri sai duoc tra ve None."""
    value = input(prompt).strip()
    if re.fullmatch(r"[+-]?[0-9]+", value) is None:
        return None
    return int(value)


def _print_items(items):
    for number, item in enumerate(items, start=1):
        print(f"{number}. {item[0]} - {item[1]} đ/kg")


def main():
    """Chay menu den khi nguoi dung chon thoat."""
    items = make_items()
    while True:
        print(TITLE)
        for line in MENU:
            print(line)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _print_items(selection_sort(items))
        elif choice == "2":
            name = input("Tên mặt hàng: ").strip()
            price = _read_integer("Giá (đồng/kg): ")
            error = add_item(items, name, price)
            if error:
                print("Lỗi: " + error)
            else:
                print("Đã thêm " + name)
        elif choice == "3":
            name = input("Tên mặt hàng: ").strip()
            price = _read_integer("Giá mới (đồng/kg): ")
            error = change_price(items, name, price)
            if error:
                print("Lỗi: " + error)
            else:
                print("Đã đổi giá " + name)
        elif choice == "4":
            count = _read_integer("Số mặt hàng cần xem: ")
            result = cheapest_k(items, count) if count is not None else None
            if result is None:
                print(f"Lỗi: Số mặt hàng phải từ 1 đến {len(items)}")
            else:
                _print_items(result)
        elif choice == "5":
            print(f"Đã thoát. Số mặt hàng: {len(items)}")
            return
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")

        print()


if __name__ == "__main__":
    main()
