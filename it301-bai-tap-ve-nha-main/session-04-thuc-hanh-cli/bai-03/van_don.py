import copy

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Minh Khôi"],
    ["JT1905824631", "Trần Thảo Vy"],
    ["JT7351049286", "Lê Hoàng Nam"],
]


def make_parcels():
    return copy.deepcopy(SAMPLE_PARCELS)


def clean(text):
    if not text:
        return ""
    first = text[0]
    if first == " " or first == "-":
        return clean(text[1:])
    return first.upper() + clean(text[1:])


def is_valid_format(cleaned_code):
    return (
        len(cleaned_code) == 12
        and cleaned_code.startswith("JT")
        and cleaned_code[2:].isdigit()
    )


def luhn_sum(digits, double):
    if not digits:
        return 0
    digit = int(digits[-1])
    if double:
        digit *= 2
        if digit > 9:
            digit -= 9
    return digit + luhn_sum(digits[:-1], not double)


def is_valid_waybill(code):
    cleaned = clean(code)
    if not is_valid_format(cleaned):
        return False
    return luhn_sum(cleaned[2:], False) % 10 == 0


def compute_check_digit(nine_digits):
    cleaned = clean(nine_digits)
    if len(cleaned) != 9 or not cleaned.isdigit():
        raise ValueError("Phải nhập đúng 9 chữ số đầu")
    total = luhn_sum(cleaned, True)
    return str((10 - (total % 10)) % 10)


def invalid_codes(codes):
    if not codes:
        return []
    first = codes[0]
    rest = invalid_codes(codes[1:])
    if is_valid_waybill(first):
        return rest
    return [first] + rest


def receive(parcels, raw_code, receiver):
    cleaned_code = clean(raw_code)
    clean_receiver = str(receiver).strip()

    if not is_valid_format(cleaned_code):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    if luhn_sum(cleaned_code[2:], False) % 10 != 0:
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    for parcel in parcels:
        if parcel[0] == cleaned_code:
            raise ValueError(f"Mã vận đơn {cleaned_code} đã được nhận")

    if not clean_receiver:
        raise ValueError("Tên người nhận không được để trống")

    new_parcel = [cleaned_code, clean_receiver]
    parcels.append(new_parcel)
    return new_parcel