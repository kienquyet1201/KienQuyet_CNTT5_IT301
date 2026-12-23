"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re


GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]
TICKET_ERROR = "Mã vé phải có dạng VJ và 4 chữ số"
GROUP_ERROR = "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
SEAT_ERROR = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
COUNT_ERROR = "Số khách phải từ 1 đến "


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    if not isinstance(text, str):
        raise ValueError(SEAT_ERROR)
    normalized_seat = text.strip().upper()
    if re.fullmatch(r"(?:[1-9]|[1-3][0-9]|40)[A-F]", normalized_seat) is None:
        raise ValueError(SEAT_ERROR)
    return int(normalized_seat[:-1]), normalized_seat[-1]


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    if not isinstance(name, str):
        raise ValueError(GROUP_ERROR)
    normalized_name = name.strip().casefold()
    for rank, group_name in enumerate(GROUPS):
        if group_name.casefold() == normalized_name:
            return rank
    raise ValueError(GROUP_ERROR)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    if not isinstance(ticket, str):
        raise ValueError(TICKET_ERROR)
    normalized_ticket = ticket.strip().upper()
    if re.fullmatch(r"VJ[0-9]{4}", normalized_ticket) is None:
        raise ValueError(TICKET_ERROR)
    if any(passenger[0] == normalized_ticket for passenger in passengers):
        raise ValueError("Hành khách đã check-in: " + normalized_ticket)

    rank = group_rank(group)
    normalized_seat = seat.strip().upper() if isinstance(seat, str) else seat
    row, seat_letter = parse_seat(normalized_seat)
    if any(passenger[2].strip().upper() == normalized_seat for passenger in passengers):
        raise ValueError("Ghế %s đã có người" % normalized_seat)

    passengers.append([normalized_ticket, GROUPS[rank], "%d%s" % (row, seat_letter)])
    return normalized_ticket


def _passenger_key(passenger):
    """Khóa tăng dần: nhóm, hàng giảm dần, chữ ghế tăng dần."""
    rank = group_rank(passenger[1])
    row, seat_letter = parse_seat(passenger[2])
    return rank, -row, seat_letter


def _insertion_sort(passengers):
    """Insertion sort in-place trên list riêng."""
    for index in range(1, len(passengers)):
        current = passengers[index]
        current_key = _passenger_key(current)
        position = index - 1
        while position >= 0 and _passenger_key(passengers[position]) > current_key:
            passengers[position + 1] = passengers[position]
            position -= 1
        passengers[position + 1] = current
    return passengers


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    copied_passengers = [[ticket, group, seat] for ticket, group, seat in passengers]
    return _insertion_sort(copied_passengers)


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    if not isinstance(k_text, str) or re.fullmatch(r"[+-]?[0-9]+", k_text.strip()) is None:
        raise ValueError(COUNT_ERROR + str(len(passengers)))
    count = int(k_text.strip())
    if count < 1 or count > len(passengers):
        raise ValueError(COUNT_ERROR + str(len(passengers)))

    invited_passengers = boarding_order(passengers)[:count]
    invited_tickets = [passenger[0] for passenger in invited_passengers]
    invited_set = set(invited_tickets)
    passengers[:] = [
        passenger for passenger in passengers if passenger[0] not in invited_set
    ]
    return invited_tickets
