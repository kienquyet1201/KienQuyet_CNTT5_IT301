# Phân Tích & Thiết Kế — VnExpress Back Forward CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem bài đang đọc
- Input: Trạng thái `reader`
- Output bình thường: In `Đang đọc: <mã>` (mặc định khi mới mở là `Đang đọc: A100`)
- Edge case: Không làm thay đổi `current`, `back` hay `forward`

### Chức năng 2: Mở bài (`visit`)
- Input: `reader` và chuỗi mã bài `text`
- Output bình thường: Chuẩn hóa mã bằng `check_code` (bỏ khoảng trắng hai đầu, viết hoa, kiểm tra `A` + 3 chữ số), đưa `reader.current` vào cuối `reader.back`, cập nhật `reader.current = code`, xóa sạch `reader.forward` và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 1 (Mở bài mới sau khi quay lại): Danh sách `forward` bị xóa sạch hoàn toàn (`forward.clear()`), không thể tiến tới bài cũ đã quay lại trước đó
  - Bẫy 2 (Đủ 5 bài): `back` là `deque(maxlen=5)`, khi đẩy thêm bài thứ 6 thì bài cũ nhất ở đầu trái tự động rơi ra ngoài, bài vừa đọc luôn nằm ở cuối phải
  - Bẫy 5 (Nhập sai): Nhập mã sai dạng (khác `A` + 3 chữ số, chuỗi rỗng) báo `Lỗi: Mã bài phải có dạng A và 3 chữ số`; mở lại đúng bài đang đọc báo `Lỗi: Bạn đang đọc bài <mã>` và giữ nguyên trạng thái

### Chức năng 3: Quay lại (`go_back`)
- Input: `reader`
- Output bình thường: Đẩy `reader.current` lên đỉnh `reader.forward` (`append`), lấy bài gần nhất ở cuối `reader.back` (`pop`) gán cho `reader.current` và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 3 (Thứ tự): Luôn lấy bài gần nhất ở cuối `back` trước (LIFO)
  - Bẫy 5 (Không có bài để quay lại): Khi `reader.back` rỗng, báo `Lỗi: Không có bài để quay lại`

### Chức năng 4: Tiến tới (`go_forward`)
- Input: `reader`
- Output bình thường: Đẩy `reader.current` vào cuối `reader.back` (`append`), lấy bài trên đỉnh `reader.forward` (`pop`) gán cho `reader.current` và in `Đang đọc: <mã>`
- Edge case:
  - Bẫy 3 (Thứ tự): Luôn lấy bài vừa rời đi gần nhất trên đỉnh `forward` trước (LIFO)
  - Bẫy 5 (Không có bài để tiến tới): Khi `reader.forward` rỗng, báo `Lỗi: Không có bài để tiến tới`

### Chức năng 5: Xem lịch sử (`history`)
- Input: `reader` và lựa chọn menu phụ (`1` Quay lại, `2` Tiến tới)
- Output bình thường: Trả về danh sách đảo ngược từ `back` hoặc `forward` để bài sẽ tới trước đứng đầu; nếu danh sách rỗng thì in `(trống)`
- Edge case:
  - Bẫy 4 (Xem không làm đổi): Dùng `list(reversed(...))` tạo bản sao để hiển thị nên tuyệt đối không làm biến đổi `reader.back` hay `reader.forward`
  - Bẫy 5 (Menu phụ sai): Nhập ngoài `1-2` thì báo lỗi và quay lại menu chính

### Chức năng 6 & Điều hướng Menu chính
- Input: Chuỗi lựa chọn chức năng (`1` đến `6`)
- Output bình thường: Chọn `6` in lời chào kết thúc và thoát vòng lặp
- Edge case: Nhập ngoài khoảng `1-6` (`abc`, `0`, `7`, `2.5`, Enter trống) -> in thông báo chọn sai và lặp lại

### Luồng chương trình (Mã giả)
```text
reader <- Reader()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU_CHÍNH()
    chon <- NHẬP().strip()
    NẾU chon == 1: in Đang đọc: reader.current
    NGƯỢC LẠI NẾU chon == 2: nhập mã bài -> gọi visit(reader, ma) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: gọi go_back(reader) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 4: gọi go_forward(reader) -> in Đang đọc: ... (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 5: hiện menu phụ 1-2 -> gọi history(reader, "back"/"forward") -> in danh sách hoặc (trống)
    NGƯỢC LẠI NẾU chon == 6: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại