"""Lọc sản phẩm theo giá của Điện máy Nguyễn Kim: danh mục luôn xếp theo (giá, mã); mọi truy vấn dùng bisect và lát cắt."""
from bisect import bisect_left
import re


def make_catalog():
    """Có sẵn. Dữ liệu mẫu: list (giá, mã, tên) đã xếp theo (giá, mã)."""
    return [(2490000, "NK1007", "Nồi chiên không dầu"), (3990000, "NK1002", "Máy lọc không khí"),
            (3990000, "NK1005", "Lò vi sóng"), (6490000, "NK1001", "Máy giặt 8kg"), (8990000, "NK1004", "Tủ lạnh 300L"),
            (8990000, "NK1008", "Điều hòa 1HP"), (12990000, "NK1003", "Tivi 55 inch"), (24990000, "NK1006", "Laptop văn phòng")]


def money(value):
    """Có sẵn. 3990000 -> "3.990.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Giá là số nguyên từ 0 đến 200000000, cho phép dấu chấm ngăn cách (3.990.000); trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(t)


def in_range(catalog, low, high):
    """Sản phẩm có low <= giá <= high (list MỚI theo thứ tự danh mục). low > high thì báo lỗi. Dùng bisect, không vòng lặp."""
    if low > high:
        raise ValueError(
            f"Khoảng giá không hợp lệ: {money(low)} - {money(high)}"
        )

    start = bisect_left(catalog, (low,))
    end = bisect_left(catalog, (high + 1,))
    return catalog[start:end]


def below(catalog, price):
    """Sản phẩm có giá < price (list MỚI). Dùng bisect, không vòng lặp."""
    end = bisect_left(catalog, (price,))
    return catalog[:end]


def at_least(catalog, price):
    """Sản phẩm có giá >= price (list MỚI). Dùng bisect, không vòng lặp."""
    start = bisect_left(catalog, (price,))
    return catalog[start:]


def suggest(catalog, budget):
    """Trả (sản phẩm đắt nhất có giá <= budget hoặc None, sản phẩm rẻ nhất có giá > budget hoặc None). Dùng bisect."""
    boundary = bisect_left(catalog, (budget + 1,))
    best = catalog[boundary - 1] if boundary > 0 else None
    next_product = catalog[boundary] if boundary < len(catalog) else None
    return best, next_product


def add_product(catalog, codes, price_text, code, name):
    """Thêm vào đúng chỗ theo (giá, mã); codes là tập mã đang có (cập nhật luôn). Trả (bộ đã thêm, vị trí đã chèn từ 0)."""
    price = check_price(price_text)
    normalized_code = code.strip().upper()
    if re.fullmatch(r"NK[0-9]{4}", normalized_code) is None:
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")
    if normalized_code in codes:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")

    normalized_name = name.strip()
    if not 1 <= len(normalized_name) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    product = (price, normalized_code, normalized_name)
    position = bisect_left(catalog, (price, normalized_code))
    catalog.insert(position, product)
    codes.add(normalized_code)
    return product, position
