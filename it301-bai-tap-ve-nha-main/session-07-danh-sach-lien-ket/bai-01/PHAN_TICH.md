# Phân Tích Lỗi — Đếm và Tìm Bài Hát Trong Danh Sách Phát Zing MP3

## 1. Chạy tay count() trên danh sách bốn bài
- Danh sách đầu vào: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
- Trước vòng lặp: total = 0, current = ZM001

| Lần lặp | Điều kiện current.next is not None | total sau khi cộng | current sau khi dời |
| :---: | :---: | :---: | :---: |
| 1 | True (ZM001.next là ZM002) | 1 | ZM002 |
| 2 | True (ZM002.next là ZM003) | 2 | ZM003 |
| 3 | True (ZM003.next là ZM004) | 3 | ZM004 |
| 4 (dừng) | False (ZM004.next là None) | Giữ nguyên 3 | Dừng tại ZM004 |

- Vòng lặp dừng khi current đang ở node cuối cùng là ZM004.
- Node ZM004 chưa được đếm vì điều kiện vòng lặp kiểm tra current.next is not None nên thoát ngay trước khi cộng total cho node cuối.

---

## 2. Đổi điều kiện của vòng while trong count
- Cần đổi điều kiện vòng lặp từ while current.next is not None: thành while current is not None: để mọi node (kể cả node cuối cùng có next là None) đều được đếm trước khi current tiến sang None.

---

## 3. Giải thích lỗi AttributeError ở empty.count()
- Vì sao lỗi xảy ra: Với danh sách mới tạo (empty), self.head là None nên current nhận giá trị None. Ngay khi kiểm tra điều kiện while current.next is not None:, Python truy cập thuộc tính .next trên đối tượng None và ném ra ngoại lệ AttributeError: NoneType object has no attribute next.
- Sau khi đổi điều kiện thành while current is not None:, lỗi này không còn nữa vì Python kiểm tra trực tiếp current is not None (kết quả False) và thoát vòng lặp ngay, trả về total = 0 an toàn.

---

## 4. Biến bị dời trong find và trạng thái head sau find(ZM003)
- Trong phương thức find, chính biến self.head đang bị dời đi sau mỗi vòng lặp qua câu lệnh self.head = self.head.next.
- Sau khi chạy lệnh find(ZM003), con trỏ self.head đang trỏ trực tiếp tới node ZM003 (làm mất lối vào tới các bài đứng trước đó là ZM001 và ZM002).

---

## 5. Trạng thái của các node ZM001, ZM002 trong bộ nhớ
- Sau khi self.head bị dời sang ZM003, trong danh sách liên kết đơn không còn tham chiếu nào trỏ tới ZM001 và ZM002 nữa.
- Trong Python, bộ thu gom rác (Garbage Collector / đếm tham chiếu) sẽ thu hồi vùng nhớ của các node không còn tham chiếu tới chúng, và hoàn toàn không còn cách nào đi ngược từ ZM003 về ZM001 hay ZM002 vì mỗi node chỉ có liên kết một chiều next đi tới phía sau.

---

## 6. Lý do find(ZM999) trả về 2 và giá trị trả về đúng
- Trước khi gọi find(ZM999), danh sách chỉ còn lại 2 node là ZM003 -> ZM004 -> None do lần tìm ZM003 trước đó làm mất 2 node đầu. Khi tìm ZM999 không thấy, vòng lặp duyệt qua 2 node khiến biến position tăng từ 0 lên 2 rồi thoát vòng lặp, sau đó lệnh return position ở cuối hàm trả về số 2.
- Khi không tìm thấy bài hát có mã code trong danh sách, phương thức find phải trả về None (return None).

---

## 7. Viết lại vòng lặp của find với biến current
```python
def find(self, code):
    position = 0
    current = self.head
    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1
    return None