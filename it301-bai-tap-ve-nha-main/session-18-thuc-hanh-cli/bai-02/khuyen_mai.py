"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    try:
        price = int(text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    normalized_name = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Sản phẩm đã có: " + clean_name)
    price = check_price(price_text)
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + clean_name)
    price = check_price(price_text)
    item_name, old_price = items[index]
    items[index] = (item_name, price)
    return item_name, old_price, price


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    return (x[1], x[0].casefold()) <= (y[1], y[0].casefold())


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left = merge_sort_items(items[:middle])
    right = merge_sort_items(items[middle:])
    merged = []
    left_index = 0
    right_index = 0

    # Trộn hai nửa đã xếp; lấy nửa trái trước nếu hai khóa bằng nhau.
    while left_index < len(left) and right_index < len(right):
        if comes_first(left[left_index], right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    return merged


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    try:
        count = int(k_text.strip())
    except (AttributeError, ValueError):
        count = 0
    if count < 1 or count > len(items):
        raise ValueError("Số sản phẩm phải từ 1 đến " + str(len(items)))
    return merge_sort_items(items)[:count]
