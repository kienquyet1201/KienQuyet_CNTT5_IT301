import copy

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    return copy.deepcopy(SAMPLE_BILLS)


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def tier(points):
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


def total_points(bills):
    if not bills:
        return 0
    return (bills[0] // 10000) + total_points(bills[1:])


def add_bill(bills, amount):
    if (
        isinstance(amount, bool)
        or not isinstance(amount, int)
        or amount < 1000
        or amount > 5000000
    ):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    bills.append(amount)
    return total_points(bills)


def count_big(bills, threshold):
    if (
        isinstance(threshold, bool)
        or not isinstance(threshold, int)
        or threshold <= 0
    ):
        raise ValueError("Ngưỡng phải là số nguyên dương")
    if not bills:
        return 0
    current = 1 if bills[0] >= threshold else 0
    return current + count_big(bills[1:], threshold)


def largest(bills):
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    rest_max = largest(bills[1:])
    if bills[0] > rest_max:
        return bills[0]
    return rest_max