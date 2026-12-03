import copy

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Vũ Quốc Huy", 32],
    ["QT609", "Đỗ Mai Quỳnh", 0],
]


def make_passengers():
    return copy.deepcopy(SAMPLE_PASSENGERS)


def is_valid_code(booking_code):
    code = str(booking_code).strip().upper()
    if len(code) != 5:
        return False
    return code[:2].isalpha() and code[2:].isdigit()


def get_first_k(passengers, k):
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return passengers[:k]


def get_last_k(passengers, k):
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return passengers[-k:]


def check_in_passenger(passengers, booking_code, full_name, luggage_kg):
    clean_code = str(booking_code).strip().upper()
    clean_name = str(full_name).strip()

    if not is_valid_code(clean_code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    for passenger in passengers:
        if passenger[0] == clean_code:
            raise ValueError(f"Mã đặt chỗ {clean_code} đã check-in")

    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    if (
        isinstance(luggage_kg, bool)
        or not isinstance(luggage_kg, int)
        or luggage_kg < 0
        or luggage_kg > 40
    ):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40")

    insert_index = len(passengers)
    for index, passenger in enumerate(passengers):
        if passenger[0] > clean_code:
            insert_index = index
            break

    new_passenger = [clean_code, clean_name, luggage_kg]
    passengers.insert(insert_index, new_passenger)
    return insert_index + 1


def search_linear(passengers, booking_code):
    target_code = str(booking_code).strip().upper()
    if not is_valid_code(target_code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons

    return None, comparisons


def search_early_stop(passengers, booking_code):
    target_code = str(booking_code).strip().upper()
    if not is_valid_code(target_code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons
        if passenger[0] > target_code:
            return None, comparisons

    return None, comparisons


def luggage_stats(passengers):
    total_kg = 0
    over_20_count = 0

    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > 20:
            over_20_count += 1

    return total_kg, over_20_count