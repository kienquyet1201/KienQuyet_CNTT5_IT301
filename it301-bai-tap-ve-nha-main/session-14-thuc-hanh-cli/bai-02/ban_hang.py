"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    code = str(code_text).strip().upper()
    if code not in menu:
        raise ValueError(f"Không có món {code}")

    quantity_text = str(qty_text).strip()
    if not quantity_text.isdigit():
        raise ValueError("Số ly phải từ 1 đến 20")
    quantity = int(quantity_text)
    if quantity < 1 or quantity > 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    sales[code] = sales.get(code, 0) + quantity
    return menu[code][0], sales[code]


def shift_report(menu, sales):
    """Các dòng thống kê: mỗi món đã bán (theo thứ tự thực đơn) và dòng tổng doanh thu."""
    lines = []
    total_revenue = 0
    for code, (name, price) in menu.items():
        quantity = sales.get(code, 0)
        if quantity > 0:
            revenue = quantity * price
            lines.append(f"{name}: {quantity} ly, {money(revenue)}đ")
            total_revenue += revenue
    lines.append(f"Tổng doanh thu: {money(total_revenue)}đ")
    return lines


def best_sellers(menu, sales):
    """Tên các món bán nhiều ly nhất (bằng nhau thì liệt kê hết, theo thứ tự thực đơn) và số ly."""
    if not sales:
        raise ValueError("Ca này chưa bán món nào")

    maximum = max(sales.values())
    names = []
    for code, (name, _) in menu.items():
        if sales.get(code, 0) == maximum:
            names.append(name)
    return names, maximum
