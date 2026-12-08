import copy

SAMPLE_ORDERS = [
    ["PC1001", "MOI", 125000],
    ["PC1002", "HUY", 85000],
    ["PC1003", "MOI", 210000],
    ["PC1004", "MOI", 64000],
    ["PC1003", "MOI", 210000],
    ["PC1005", "HUY", 95000],
    ["PC1006", "MOI", 340000],
]


def make_sample_orders():
    return copy.deepcopy(SAMPLE_ORDERS)


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, status, amount):
    clean_code = str(code).strip().upper()
    clean_status = str(status).strip().upper()

    if not clean_code:
        raise ValueError("Mã đơn không được để trống")
    if clean_status not in ("MOI", "HUY"):
        raise ValueError("Trạng thái phải là MOI hoặc HUY")
    if isinstance(amount, bool):
        raise ValueError("Số tiền phải là số nguyên dương")
    if isinstance(amount, str):
        text = amount.strip()
        if not text or not text.isdigit():
            raise ValueError("Số tiền phải là số nguyên dương")
        value = int(text)
    elif isinstance(amount, int):
        value = amount
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if value <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    for order in orders:
        if order[0] == clean_code:
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    new_order = [clean_code, clean_status, value]
    orders.append(new_order)
    return new_order


def clean_orders(orders):
    seen_codes = set()
    write = 0
    total_before = len(orders)

    for read in range(total_before):
        order = orders[read]
        code = order[0]
        status = order[1]
        if status == "MOI" and code not in seen_codes:
            seen_codes.add(code)
            orders[write] = order
            write += 1

    del orders[write:]
    removed_count = total_before - write
    return removed_count, write


def summarize_orders(orders):
    new_count = 0
    cancel_count = 0
    total_revenue = 0
    seen_codes = set()
    duplicate_codes = []

    for code, status, amount in orders:
        if code in seen_codes:
            if code not in duplicate_codes:
                duplicate_codes.append(code)
        else:
            seen_codes.add(code)

        if status == "MOI":
            new_count += 1
            total_revenue += amount
        elif status == "HUY":
            cancel_count += 1

    return {
        "total": len(orders),
        "new_count": new_count,
        "cancel_count": cancel_count,
        "total_revenue": total_revenue,
        "duplicates": duplicate_codes,
    }