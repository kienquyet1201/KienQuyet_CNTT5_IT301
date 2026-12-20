class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self.issued = 0

    def enqueue(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return value

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size


def incoming(queue, phone_text):
    if not isinstance(phone_text, str):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    phone = phone_text.strip()
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    current = queue.head
    while current is not None:
        if current.value[1] == phone:
            raise ValueError(f"Số {phone} đang trong hàng chờ")
        current = current.next

    queue.issued += 1
    code = f"CG{queue.issued:03d}"
    call = (code, phone)
    queue.enqueue(call)
    return call


def answer(queue):
    if queue.is_empty():
        raise ValueError("Không có cuộc gọi đang chờ")
    return queue.dequeue()


def make_queue():
    queue = LinkedQueue()
    for phone in ["0901234567", "0912000111", "0388765432"]:
        incoming(queue, phone)
    return queue


def waiting(queue):
    result = []
    current = queue.head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result