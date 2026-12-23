"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""

import re


PRICE_ERROR = "Giá phải là số nguyên từ 1000 đến 500000"
EMPTY_NAME_ERROR = "Tên mặt hàng không được để trống"


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    if not isinstance(text, str):
        raise ValueError(PRICE_ERROR)
    cleaned_text = text.strip()
    if re.fullmatch(r"[+-]?[0-9]+", cleaned_text) is None:
        raise ValueError(PRICE_ERROR)
    price = int(cleaned_text)
    if price < 1000 or price > 500000:
        raise ValueError(PRICE_ERROR)
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    normalized_name = name.strip().casefold()
    for index, (item_name, _price) in enumerate(items):
        if item_name.strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError(EMPTY_NAME_ERROR)
    if find_index(items, cleaned_name) != -1:
        raise ValueError("Mặt hàng đã có: " + cleaned_name)
    price = check_price(price_text)
    items.append([cleaned_name, price])
    return cleaned_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError(EMPTY_NAME_ERROR)
    item_index = find_index(items, cleaned_name)
    if item_index == -1:
        raise ValueError("Không có mặt hàng " + cleaned_name)
    new_price = check_price(price_text)
    item_name = items[item_index][0]
    old_price = items[item_index][1]
    items[item_index][1] = new_price
    return item_name, old_price, new_price


def _selection_sort(items, limit):
    """Selection sort in-place trên list riêng, chỉ thực hiện limit lượt."""
    for start in range(limit):
        min_index = start
        for index in range(start + 1, len(items)):
            current_key = (items[index][1], items[index][0].strip().casefold())
            min_key = (items[min_index][1], items[min_index][0].strip().casefold())
            if current_key < min_key:
                min_index = index
        if min_index != start:
            items[start], items[min_index] = items[min_index], items[start]
    return items


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    copied_items = [[name, price] for name, price in items]
    return _selection_sort(copied_items, max(len(copied_items) - 1, 0))


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    if not isinstance(k_text, str) or re.fullmatch(r"[+-]?[0-9]+", k_text.strip()) is None:
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    count = int(k_text.strip())
    if count < 1 or count > len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    copied_items = [[name, price] for name, price in items]
    _selection_sort(copied_items, count)
    return copied_items[:count]
