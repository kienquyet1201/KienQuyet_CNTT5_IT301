SAMPLE_SIZE = (5, 10)
SAMPLE_BOOKED = [
    "A3", "A4",
    "C5", "C6", "C7",
    "D2", "D3", "D8",
    "E1", "E10",
]


def make_hall(rows, cols):
    if isinstance(rows, bool) or not isinstance(rows, int) or rows < 1 or rows > 26:
        raise ValueError("Số hàng phải từ 1 đến 26")
    if isinstance(cols, bool) or not isinstance(cols, int) or cols < 1:
        raise ValueError("Số ghế mỗi hàng phải là số nguyên dương")
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    hall = make_hall(*SAMPLE_SIZE)
    for seat in SAMPLE_BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    if not hall:
        return ""
    cols = len(hall[0])
    header = "   " + " ".join(f"{c:>2}" for c in range(1, cols + 1))
    lines = [header]
    for r, row in enumerate(hall):
        label = chr(ord("A") + r)
        cells = " ".join(f"{cell:>2}" for cell in row)
        lines.append(f"{label}  {cells}")
    return "\n".join(lines)


def seat_name(row_idx, col_idx):
    return f"{chr(ord('A') + row_idx)}{col_idx + 1}"


def parse_seat(raw_seat, rows, cols):
    if not isinstance(raw_seat, str):
        raise ValueError("Ghế không hợp lệ")
    seat = raw_seat.strip().upper()
    if len(seat) < 2 or not seat[0].isalpha() or not seat[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_idx = ord(seat[0]) - ord("A")
    col_num = int(seat[1:])
    if row_idx < 0 or row_idx >= rows or col_num < 1 or col_num > cols:
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_idx, col_num - 1, f"{seat[0]}{col_num}"


def free_count(hall):
    total = 0
    for row in hall:
        for cell in row:
            if cell == ".":
                total += 1
    return total


def book(hall, raw_seat):
    rows = len(hall)
    cols = len(hall[0]) if rows > 0 else 0
    row_idx, col_idx, normalized = parse_seat(raw_seat, rows, cols)
    if hall[row_idx][col_idx] == "X":
        raise ValueError(f"Ghế {normalized} đã có người đặt")
    hall[row_idx][col_idx] = "X"
    return normalized


def cancel(hall, raw_seat):
    rows = len(hall)
    cols = len(hall[0]) if rows > 0 else 0
    row_idx, col_idx, normalized = parse_seat(raw_seat, rows, cols)
    if hall[row_idx][col_idx] == ".":
        raise ValueError(f"Ghế {normalized} chưa được đặt")
    hall[row_idx][col_idx] = "."
    return normalized


def find_block(hall, k):
    if isinstance(k, bool) or not isinstance(k, int) or k < 1 or k > 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for row_idx, row in enumerate(hall):
        streak = 0
        for col_idx, cell in enumerate(row):
            if cell == ".":
                streak += 1
                if streak == k:
                    start_col = col_idx - k + 1
                    return seat_name(row_idx, start_col), seat_name(row_idx, col_idx)
            else:
                streak = 0
    return None