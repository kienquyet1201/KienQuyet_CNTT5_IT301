PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        parts = []
        cur = self.head
        while cur:
            parts.append(str(cur.value))
            cur = cur.next
        return " -> ".join(parts + ["None"])

    def count(self):
        n, cur = 0, self.head
        while cur:
            n += 1
            cur = cur.next
        return n

    def add_last(self, value):
        node = Node(value)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def _node_at(self, index):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        cur = self.head
        for _ in range(index):
            if not cur:
                raise IndexError("Chỉ số ngoài phạm vi")
            cur = cur.next
        if not cur:
            raise IndexError("Chỉ số ngoài phạm vi")
        return cur

    def get(self, index):
        return self._node_at(index).value

    def insert_at(self, index, value):
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            self.head = Node(value, self.head)
            if not self.tail:
                self.tail = self.head
            return
        prev = self._node_at(index - 1)
        prev.next = Node(value, prev.next)
        if not prev.next.next:
            self.tail = prev.next

    def remove_at(self, index):
        if index < 0 or not self.head:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            val = self.head.value
            self.head = self.head.next
            if not self.head:
                self.tail = None
            return val
        prev = self._node_at(index - 1)
        if not prev.next:
            raise IndexError("Chỉ số ngoài phạm vi")
        target = prev.next
        prev.next = target.next
        if target is self.tail:
            self.tail = prev
        return target.value


def make_list():
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("KH") or not (code[2:].isascii() and code[2:].isdigit()):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    cur = customers.head
    while cur:
        if cur.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        cur = cur.next
    return code


def parse_position(text, largest):
    try:
        pos = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if not (1 <= pos <= largest):
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos


def deposit(customers, text):
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    code = check_code(customers, text)
    pos = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos - 1, code)
    return code, pos


def cancel_at(customers, position_text):
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos = parse_position(position_text, n)
    return customers.remove_at(pos - 1), pos


def page(customers, start_text):
    n = customers.count()
    if n == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, n)
    cur = customers._node_at(start - 1)
    res = []
    while cur and len(res) < PAGE_SIZE:
        res.append((start + len(res), cur.value))
        cur = cur.next
    return res