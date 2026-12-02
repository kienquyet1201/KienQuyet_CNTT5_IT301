# Phân Tích & Thiết Kế — GHTK Daily Orders CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem danh sách đơn và tổng tiền thu hộ
- Input: Danh sách orders
- Output bình thường: In từng dòng <STT>. <mã> | <người nhận> | <quận> | <tiền>đ và dòng cuối Tổng: <n> đơn, thu hộ <tổng>đ
- Edge case: Danh sách rỗng thì chỉ in Tổng: 0 đơn, thu hộ 0đ

### Chức năng 2: Thêm đơn mới
- Input: orders, ma_don, nguoi_nhan, quan, tien_thu_ho
- Output bình thường: Chuẩn hóa mã (strip().upper()), thêm đơn vào cuối danh sách và in Đã thêm đơn <mã>. Hiện có <n> đơn.
- Edge case (Bẫy 1): Mã trống, mã trùng (kể cả chữ thường như gh1001), người nhận trống, quận trống hoặc tiền thu hộ không phải số nguyên >= 0 (-5000, 12.5, abc) thì báo ValueError, in Lỗi: <thông báo> và giữ nguyên danh sách

### Chức năng 3: Tra cứu đơn theo mã
- Input: orders và ma_don cần tìm
- Output bình thường: In Tìm thấy: <mã> | <người nhận> | <quận> | <tiền>đ (đã so sánh <k> mã). hoặc Không tìm thấy đơn <mã> (đã so sánh <n> mã).
- Edge case (Bẫy 2): Nhập chữ thường hoặc thừa khoảng trắng (gh1003) vẫn chuẩn hóa thành GH1003 để tìm; nếu không tồn tại thì số lần so sánh bằng đúng tổng số đơn n

### Chức năng 4: Đếm đơn theo quận
- Input: orders và tên quận quan
- Output bình thường: In Quận <tên> có <k> đơn.
- Edge case: Không phân biệt chữ hoa/thường và bỏ khoảng trắng thừa; nếu không có đơn nào hoặc danh sách rỗng thì in 0

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in Đã lưu ca làm việc. Tạm biệt! và thoát vòng lặp
- Edge case (Bẫy 3): Nhập ngoài khoảng 1-5 (abc, 7, 2.5, Enter trống) thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại

### Luồng chương trình (Mã giả)
```text
orders <- make_orders()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: in danh sách đơn và tổng tiền thu hộ
    NGƯỢC LẠI NẾU chon == 2: nhập 4 trường -> kiểm tra hợp lệ -> thêm đơn (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: nhập mã -> chuẩn hóa -> duyệt tuần tự tìm kiếm và đếm số bước so sánh
    NGƯỢC LẠI NẾU chon == 4: nhập quận -> đếm số đơn khớp tên quận (không phân biệt hoa/thường)
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại
```

---

## 2. Bảng số lần so sánh của Chức năng 3

### Với 5 đơn mẫu ban đầu (n = 5)

| Trường hợp | Ví dụ mã | Vị trí | Số lần so sánh |
| :--- | :---: | :---: | :---: |
| Mã ở đầu danh sách | GH1001 | Đầu tiên | 1 |
| Mã ở giữa danh sách | GH1003 | Giữa | 3 |
| Mã ở cuối danh sách | GH1005 | Cuối cùng | 5 |
| Mã không tồn tại | GH9999 | Không có | 5 |

### Tổng quát với n đơn hàng

| Trường hợp | Số bước so sánh |
| :--- | :---: |
| Tốt nhất (ở đầu danh sách) | 1 bước |
| Trung bình | n / 2 bước |
| Xấu nhất (ở cuối hoặc không tồn tại) | n bước |

---

## 3. Độ phức tạp thời gian (Big-O) theo n

| Chức năng | Độ phức tạp | Giải thích ngắn gọn |
| :--- | :---: | :--- |
| 1. Xem danh sách & tính tổng | O(n) | Duyệt qua toàn bộ n đơn một lần để in và cộng dồn tiền |
| 2. Thêm đơn mới | O(n) | Phải duyệt tối đa n đơn để kiểm tra trùng mã trước khi append |
| 3. Tra cứu đơn theo mã | O(n) | Tìm kiếm tuyến tính từ đầu danh sách, xấu nhất duyệt hết n đơn |
| 4. Đếm đơn theo quận | O(n) | Bắt buộc kiểm tra tên quận của toàn bộ n đơn trong danh sách |
