"""Nghiep vu quan ly bang gia rau cu Bach Hoa Xanh."""


MIN_PRICE = 1000
MAX_PRICE = 500000

PRICE_ERROR = "Giá phải là số nguyên từ 1000 đến 500000"
EMPTY_NAME_ERROR = "Tên mặt hàng không được để trống"


def make_items():
    """Tao danh sach hang theo dung thu tu nhap hang ban dau."""
    return [
        ["Hành lá", 8000],
        ["Cà chua", 25000],
        ["Khoai tây", 32000],
        ["Cải ngọt", 18000],
        ["Cà rốt", 22000],
    ]


def is_valid_price(price):
    """Kiem tra gia la so nguyen nam trong gioi han cho phep."""
    return type(price) is int and MIN_PRICE <= price <= MAX_PRICE


def find_item_index(items, name):
    """Tim mat hang khong phan biet hoa thuong va bo khoang trang."""
    normalized_name = name.strip().casefold()
    for index, item in enumerate(items):
        if item[0].strip().casefold() == normalized_name:
            return index
    return -1


def selection_sort(items):
    """Tra ve ban sao duoc Selection sort theo gia, sau do theo ten."""
    copied_items = [[item[0], item[1]] for item in items]
    for start in range(len(copied_items) - 1):
        min_index = start
        for index in range(start + 1, len(copied_items)):
            current_key = (
                copied_items[index][1],
                copied_items[index][0].strip().casefold(),
            )
            min_key = (
                copied_items[min_index][1],
                copied_items[min_index][0].strip().casefold(),
            )
            if current_key < min_key:
                min_index = index
        if min_index != start:
            copied_items[start], copied_items[min_index] = (
                copied_items[min_index],
                copied_items[start],
            )
    return copied_items


def add_item(items, name, price):
    """Them mat hang hop le; tra ve chuoi loi, hoac None neu thanh cong."""
    cleaned_name = name.strip()
    if not cleaned_name:
        return EMPTY_NAME_ERROR
    if find_item_index(items, cleaned_name) != -1:
        return "Mặt hàng đã có: " + cleaned_name
    if not is_valid_price(price):
        return PRICE_ERROR
    items.append([cleaned_name, price])
    return None


def change_price(items, name, price):
    """Doi gia mat hang; tra ve chuoi loi, hoac None neu thanh cong."""
    cleaned_name = name.strip()
    if not cleaned_name:
        return EMPTY_NAME_ERROR
    item_index = find_item_index(items, cleaned_name)
    if item_index == -1:
        return "Không có mặt hàng " + cleaned_name
    if not is_valid_price(price):
        return PRICE_ERROR
    items[item_index][1] = price
    return None


def cheapest_k(items, count):
    """Tra ve count mat hang re nhat theo thu tu gia/t ten, khong sua list goc."""
    if type(count) is not int or count < 1 or count > len(items):
        return None

    copied_items = [[item[0], item[1]] for item in items]
    for start in range(count):
        min_index = start
        for index in range(start + 1, len(copied_items)):
            current_key = (
                copied_items[index][1],
                copied_items[index][0].strip().casefold(),
            )
            min_key = (
                copied_items[min_index][1],
                copied_items[min_index][0].strip().casefold(),
            )
            if current_key < min_key:
                min_index = index
        if min_index != start:
            copied_items[start], copied_items[min_index] = (
                copied_items[min_index],
                copied_items[start],
            )
    return copied_items[:count]
