class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Player:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_last(self, code):
        node = Node(code)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def play_first(self):
        if self.head is None:
            return "Danh sách phát đang trống."
        self.current = self.head
        return "Đang phát: " + self.current.value

    def next_song(self):
        if self.current is None:
            return "Chưa phát bài nào."
        if self.current.next is None:
            return "Đã ở bài cuối, không thể chuyển tiếp."
        self.current = self.current.next
        return "Đang phát: " + self.current.value

    def prev_song(self):
        if self.current is None:
            return "Chưa phát bài nào."
        if self.current.prev is None:
            return "Đã ở bài đầu, không thể lùi."
        self.current = self.current.prev
        return "Đang phát: " + self.current.value


player = Player()
for code in ["ZM001", "ZM002", "ZM003"]:
    player.add_last(code)
print(player.play_first())
print(player.next_song())
print(player.prev_song())
print(player.prev_song())
print(player.next_song())
print(player.next_song())
print(player.next_song())
print(player.next_song())
print("Bài đang phát:", player.current.value)

new_player = Player()
print(new_player.next_song())
print(new_player.play_first())