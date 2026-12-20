# Phân Tích & Thiết Kế — VnExpress Back Forward CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem bài đang đọc
- Input: Trạng thái hiện tại của `reader` (`current`, `back`, `forward`)
- Output bình thường: In `Đang đọc: <mã>` (mặc định ban đầu là `Đang đọc: A100`)
- Edge case: Không làm thay đổi `current`, `back` hay `forward`

### Chức năng 2: Mở bài (`visit`)
- Input: `reader` và chuỗi mã bài `text`
- Output bình thường: Chuẩn hóa mã qua `check_code` (bỏ khoảng trắng hai đầu, viết hoa, kiểm tra `A` + 3 chữ số), đưa `reader.current` vào cuối `reader.back`, gán `reader.current = code`, xóa sạch `reader.forward` và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 1 (Mở bài mới sau khi quay lại): `reader.forward.clear()` xóa sạch danh sách tiến tới nên không thể tiến tới các bài đã rời đi trước đó
  - Bẫy 2 (Đủ 5 bài): `back` dùng `deque(maxlen=5)`, khi thêm bài thứ 6 thì bài cũ nhất ở đầu trái tự rơi ra và bài vừa đọc luôn nằm ở cuối phải
  - Bẫy 5 (Nhập sai): Mã sai định dạng báo `Lỗi: Mã bài phải có dạng A và 3 chữ số`; mở lại đúng bài đang đọc báo `Lỗi: Bạn đang đọc bài <mã>`

### Chức năng 3: Quay lại (`go_back`)
- Input: `reader`
- Output bình thường: Đẩy `reader.current` vào cuối `reader.forward` (`append`), lấy bài gần nhất ở cuối `reader.back` (`pop`) làm `reader.current` mới và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 3 (Thứ tự): Luôn lấy bài gần nhất ở cuối `back` trước (LIFO)
  - Bẫy 5 (Không có bài để quay lại): Khi `reader.back` rỗng, báo `Lỗi: Không có bài để quay lại`

### Chức năng 4: Tiến tới (`go_forward`)
- Input: `reader`
- Output bình thường: Đẩy `reader.current` vào cuối `reader.back` (`append`), lấy bài trên đỉnh `reader.forward` (`pop`) làm `reader.current` mới và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 3 (Thứ tự): Luôn lấy bài vừa rời đi gần nhất trên đỉnh `forward` trước (LIFO)
  - Bẫy 5 (Không có bài để tiến tới): Khi `reader.forward` rỗng, báo `Lỗi: Không có bài để tiến tới`

### Chức năng 5: Xem lịch sử (`history`)
- Input: `reader` và lựa chọn menu phụ (`1` Quay lại, `2` Tiến tới)
- Output bình thường: Trả về danh sách đảo ngược từ `back` hoặc `forward` để bài sẽ tới trước đứng trước; nếu rỗng thì in `(trống)`
- Edge case:
  - Bẫy 4 (Xem không làm đổi): Dùng `list(reversed(...))` tạo bản sao mới nên không làm thay đổi `reader.back` hay `reader.forward`
  - Bẫy 5 (Menu phụ sai): Chọn khác `1` hoặc `2` thì báo `Lựa chọn không hợp lệ.`

### Chức năng 6 & Điều hướng Menu chính
- Input: Chuỗi lựa chọn (`1` đến `6`)
- Output bình thường: Chọn `6` in `Tạm biệt!` và thoát vòng lặp
- Edge case (Bẫy 5): Nhập ngoài khoảng `1-6` (`abc`, `0`, `7`, Enter trống) -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và lặp lại

### Luồng chương trình (Mã giả)
```text
reader <- Reader()
IN MENU
LẶP VÔ HẠN:
    choice <- NHẬP("Chọn chức năng (1-6): ").strip()
    NẾU choice == "1": in Đang đọc: reader.current
    NGƯỢC LẠI NẾU choice == "2": nhập mã bài -> gọi visit(reader, text) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU choice == "3": gọi go_back(reader) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU choice == "4": gọi go_forward(reader) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU choice == "5": chọn 1 hoặc 2 -> gọi history(reader, "back"/"forward") -> in danh sách hoặc (trống)
    NGƯỢC LẠI NẾU choice == "6": in Tạm biệt! -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai
    IN DÒNG TRỐNG VÀ IN LẠI MENU
