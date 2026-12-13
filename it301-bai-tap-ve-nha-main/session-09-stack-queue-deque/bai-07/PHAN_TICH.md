# Phân tích lỗi: hàng yêu cầu hỗ trợ dùng deque

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | waiting (trái → phải) | Trả về |
|---|---|---|
| `desk = SupportDesk()` | `[]` | — |
| `desk.add("YC01")` | `['YC01']` | — |
| `desk.add("YC02")` | `['YC01', 'YC02']` | — |
| `desk.add("YC03")` | `['YC01', 'YC02', 'YC03']` | — |
| `desk.add_urgent("GAP1")` | `['YC01', 'YC02', 'YC03', 'GAP1']` | — |
| `desk.serve()` (lượt 1) | `['YC01', 'YC02', 'YC03']` | `'GAP1'` |
| `desk.serve()` (lượt 2) | `['YC01', 'YC02']` | `'YC03'` |
| `desk.serve()` (lượt 3) | `['YC01']` | `'YC02'` |
| `desk.add("YC04")` | `['YC01', 'YC04']` | — |
| `desk.serve()` (lượt 4) | `['YC01']` | `'YC04'` |
| `desk.serve()` (lượt 5) | `[]` | `'YC01'` |
| `desk.serve()` (lượt 6) | `[]` | `IndexError: pop from an empty deque` |

ADT đang hoạt động: **ngăn xếp (Stack — LIFO)**, vì `add` và `add_urgent` đều gọi `append` (thêm bên phải) còn `serve` gọi `pop` (lấy bên phải).

## 2. Vì sao GAP1 vẫn ra đầu tiên
- Ở kịch bản hiện tại, `GAP1` được gọi ngay sau `YC01`, `YC02`, `YC03` và ngay trước lượt `serve()` đầu tiên, nên `append("GAP1")` đẩy nó ra ngoài cùng bên phải — đúng vị trí mà `pop()` lấy ra đầu tiên. Đây chỉ là trùng hợp do thứ tự gọi lệnh.
- Nếu thêm một yêu cầu thường (ví dụ `desk.add("YC99")`) ngay sau `GAP1`, `YC99` sẽ nằm bên phải `GAP1` và bị `pop()` lấy ra trước, khiến yêu cầu gấp `GAP1` phải chờ sau.

## 3. Sửa serve, add_urgent; hai yêu cầu gấp
- **Cách sửa:** Giữ `add(code)` dùng `self.waiting.append(code)` (xếp cuối bên phải); sửa `add_urgent(code)` thành `self.waiting.appendleft(code)` (đưa lên đầu bên trái); sửa `serve()` thành `self.waiting.popleft()` (lấy từ đầu bên trái).
- **Với hai yêu cầu gấp `G1` rồi `G2`:** Gọi `add_urgent("G1")` đưa `G1` vào đầu trái, sau đó gọi `add_urgent("G2")` đưa `G2` lên trước `G1` (`deque(['G2', 'G1', ...])`). Khi gọi `serve()`, **`G2` được phục vụ trước rồi mới tới `G1`**, đúng theo đặc tả *"nhiều yêu cầu gấp thì cái đến sau đứng trước"*.

## 4. Hàng rỗng
- Trong `serve()`, kiểm tra nếu `not self.waiting` thì trả về `None` ngay; nếu không rỗng mới `popleft()`, ghi vào `recent` và trả mã.
- **Không nên ghi `None` vào `recent`**, vì `recent` lưu 3 mã yêu cầu thực tế đã phục vụ gần nhất để trưởng ca kiểm tra; ghi `None` sẽ làm lẫn giá trị rỗng vào lịch sử phục vụ thật và đẩy mất mã hợp lệ.

## 5. recent với maxlen
- `recent` dùng `deque(maxlen=3)` với `appendleft`: khi đã đủ 3 mã (ví dụ `['YC04', 'YC03', 'YC02']`, mới nhất ở trái) và gọi thêm một mã mới ở đầu trái, mã **cũ nhất ở đầu phải** (`'YC02'`) sẽ tự động bị đẩy ra ngoài.
- Nếu đổi sang dùng `self.recent.append(code)` (thêm mới vào phải, tự bỏ cũ nhất ở trái khi đầy), thứ tự lưu bên trong sẽ là cũ → mới; khi đó `recent_list()` cần đổi thành `return list(reversed(self.recent))` (hoặc `return list(self.recent)[::-1]`) để trả về danh sách **mới nhất trước**.

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `d = SupportDesk(); d.serve(); d.recent_list()` | `None`, `[]` | `None`, `[]` |
| `d = SupportDesk(); d.add_urgent("G1"); d.add_urgent("G2"); [d.serve(), d.serve()]` | `["G2", "G1"]` | `["G2", "G1"]` |
| `d = SupportDesk(); [d.add(f"YC{i}") for i in range(1,6)]; [d.serve() for _ in range(5)]; d.recent_list()` | `["YC5", "YC4", "YC3"]` | `["YC5", "YC4", "YC3"]` |
| `d = SupportDesk(); d.add("A1"); d.add("A2"); r1 = d.serve(); d.add_urgent("U1"); d.add("A3"); [r1, d.serve(), d.serve(), d.serve()]` | `["A1", "U1", "A2", "A3"]` | `["A1", "U1", "A2", "A3"]` |