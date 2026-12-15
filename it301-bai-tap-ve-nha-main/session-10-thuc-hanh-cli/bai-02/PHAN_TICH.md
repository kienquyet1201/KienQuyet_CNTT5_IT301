# Phân Tích & Thiết Kế — Mobifone Call Queue CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem hàng chờ
- Input: Hàng đợi liên kết `queue` (`LinkedQueue`)
- Output bình thường: Duyệt qua các node từ `head` đến `tail` bằng hàm `waiting(queue)`, in từng cuộc gọi theo dạng `<STT>. <mã> | <số_điện_thoại>` và dòng cuối `Đang chờ: <n> cuộc gọi`
- Edge case: Khi hàng chờ trống (`queue.is_empty()` là `True`), chỉ in `Đang chờ: 0 cuộc gọi`

### Chức năng 2: Có cuộc gọi đến (`incoming`)
- Input: `queue` và chuỗi số điện thoại `phone_text`
- Output bình thường: Loại bỏ khoảng trắng hai đầu bằng `strip()`, kiểm tra đúng 10 chữ số bắt đầu bằng `0` và chưa nằm trong hàng chờ hiện tại -> tăng `queue.issued`, tạo mã `"CG" + số lượt đã cấp (3 chữ số)`, xếp vào `tail` bằng `enqueue()` và in `Đã xếp <mã> (<số_điện_thoại>), vị trí <k>.`
- Edge case:
  - Bẫy 1 (Nhận hết rồi có cuộc gọi mới): Khi hàng chờ rỗng (`head` và `tail` đều là `None`), cuộc gọi mới được gán cho cả `head` và `tail`, `_size` tăng thành `1`, vị trí `1`
  - Bẫy 3 (Số đang chờ gọi lại): Nếu số điện thoại đã có trong hàng chờ thì báo `ValueError("Số <số> đang trong hàng chờ")` và giữ nguyên hàng; nếu số đã được nghe xong ở chức năng 3 thì được gọi lại bình thường và cấp mã mới tăng tiếp theo `queue.issued`
  - Bẫy 4 (Nhập sai): Thiếu/thừa chữ số, không bắt đầu bằng `0`, có chữ cái hoặc rỗng -> báo `ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")`

### Chức năng 3: Nhận cuộc gọi (`answer`)
- Input: `queue`
- Output bình thường: Lấy cuộc gọi đầu hàng qua `queue.dequeue()`, dời `head = head.next`, giảm `_size` và in `Đang nghe <mã> (<số_điện_thoại>).`
- Edge case:
  - Bẫy 1 (Lấy phần tử cuối cùng): Khi hàng chỉ còn 1 phần tử (`head` và `tail` trỏ cùng 1 node), `dequeue()` đưa cả `head` và `tail` về `None` và `_size = 0`
  - Bẫy 4 (Nhận khi hàng trống): `answer(queue)` báo `ValueError("Không có cuộc gọi đang chờ")` (còn `queue.dequeue()` báo `IndexError("hàng đợi rỗng")`), chương trình bắt lỗi và tiếp tục chạy

### Chức năng 4: Xem cuộc gọi tiếp theo (`peek`)
- Input: `queue`
- Output bình thường: Đọc phần tử ở `head` qua `queue.peek()` mà không xóa node, in `Tiếp theo: <mã> (<số_điện_thoại>)`
- Edge case:
  - Bẫy 2 (Xem không lấy ra): Gọi xem hai lần liên tiếp vẫn trả về cùng cuộc gọi đầu hàng và `queue.size()` không đổi
  - Bẫy 4 (Xem khi hàng trống): `queue.peek()` báo `IndexError("hàng đợi rỗng")`, chương trình bắt ngoại lệ và in thông báo lỗi

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn chức năng (`1` đến `5`)
- Output bình thường: Chọn `5` in lời chào kết thúc và thoát vòng lặp
- Edge case: Nhập ngoài khoảng `1-5` (`abc`, `0`, `6`, `2.5`, Enter trống) -> in thông báo chọn sai và hỏi lại

### Luồng chương trình (Mã giả)
```text
queue <- make_queue()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: duyệt waiting(queue) -> in từng cuộc gọi -> in Đang chờ: queue.size() cuộc gọi
    NGƯỢC LẠI NẾU chon == 2: nhập phone_text -> gọi incoming(queue, phone_text) -> in Đã xếp ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: gọi answer(queue) -> in Đang nghe ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 4: gọi queue.peek() -> in Tiếp theo: ... (bắt IndexError in lỗi)
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại