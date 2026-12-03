import copy

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return copy.deepcopy(SAMPLE_BOOKS)


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def total_stats(books):
    total_titles = len(books)
    total_copies = 0
    total_value = 0

    for book in books:
        total_copies += book[2]
        total_value += book[2] * book[3]

    return total_titles, total_copies, total_value


def find_book(books, book_id):
    target_id = str(book_id).strip().upper()
    for book in books:
        if book[0] == target_id:
            return book
    return None


def restock_book(books, book_id, added_qty):
    if isinstance(added_qty, bool) or not isinstance(added_qty, int) or added_qty <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    target_id = str(book_id).strip().upper()
    book = find_book(books, target_id)
    if book is None:
        raise ValueError(f"Mã sách {target_id} không có trong kho")

    book[2] += added_qty
    return book


def add_book(books, book_id, title, price, stock):
    clean_id = str(book_id).strip().upper()
    clean_title = str(title).strip()

    if not clean_id:
        raise ValueError("Mã sách không được để trống")

    if find_book(books, clean_id) is not None:
        raise ValueError(f"Mã sách {clean_id} đã tồn tại")

    if not clean_title:
        raise ValueError("Tên sách không được để trống")

    if isinstance(price, bool) or not isinstance(price, int) or price <= 0:
        raise ValueError("Giá bán phải là số nguyên dương")

    if isinstance(stock, bool) or not isinstance(stock, int) or stock <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    new_book = [clean_id, clean_title, stock, price]
    books.append(new_book)
    return new_book


def sell_book(books, book_id, sell_qty):
    target_id = str(book_id).strip().upper()
    book = find_book(books, target_id)
    if book is None:
        raise ValueError(f"Mã sách {target_id} không có trong kho")

    if isinstance(sell_qty, bool) or not isinstance(sell_qty, int) or sell_qty <= 0:
        raise ValueError("Số lượng phải là số nguyên dương")

    if sell_qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= sell_qty
    return book


def top_books(books, limit=3):
    sorted_books = sorted(books, key=lambda book: book[2], reverse=True)
    return sorted_books[:limit]