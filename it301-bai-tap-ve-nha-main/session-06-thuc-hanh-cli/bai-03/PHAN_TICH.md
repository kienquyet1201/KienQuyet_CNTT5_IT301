# Phân Tích & Thiết Kế — Hệ Thống Dọn Danh Sách Đơn Thuốc Online Pharmacity

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem danh sách đơn hiện tai
- Input: Danh sách đơn thuốc orders (mỗi phần tử dạng [mã_đơn, trạng_thái, số_tiền])
- Output bình thường: In danh sách đơn thuốc theo từng dòng và dòng tổng kết số đơn cùng trạng thái hiện tại
- Edge case: Danh sách rỗng thì thông báo không có đơn nào trong danh sách

### Chức năng 2: Thêm đơn mới
- Input: Danh sách orders, mã đơn, trạng thái (MOI hoặc HUY) và số tiền
- Output bình thường: Chuẩn hóa trạng thái và kiểm tra dữ liệu hợp lệ, thêm đơn mới vào cuối danh sách và in xác nhận
- Edge case: Mã đơn trùng lặp, trạng thái không hợp lệ hoặc số tiền âm/không hợp lệ thì báo lỗi rõ ràng và giữ nguyên danh sách

### Chức năng 3: Dọn danh sách (xóa đơn HUY hoặc đơn trùng mã)
- Input: Danh sách orders
- Output bình thường: Dọn tại chỗ danh sách theo một lượt (two-pointer: chỉ số đọc và chỉ số ghi) để giữ nguyên thứ tự thời gian nhận của các đơn hợp lệ, loại bỏ các đơn có trạng thái HUY và các đơn bị trùng mã đơn (giữ đơn hợp lệ đầu tiên), cắt phần dư thừa ở cuối list và in số đơn đã loại bỏ cùng số đơn còn lại
- Edge case:
  - Danh sách có 200.000 đơn: chạy một lượt O(n) tại chỗ, không gọi remove trong vòng lặp (tránh O(n^2)), hoàn thành nhanh và an toàn
  - Đơn bị hủy hoặc trùng mã với đơn MOI trước đó: giữ đơn MOI hợp lệ đầu tiên, loại toàn bộ đơn HUY và các bản trùng phía sau
  - Danh sách rỗng hoặc tất cả đều HUY: trả về danh sách rỗng và báo số đơn loại bỏ chuẩn xác

### Chức năng 4: Thống kê theo trạng thái và mã đơn
- Input: Danh sách orders
- Output bình thường: Đếm số lượng từng trạng thái (MOI, HUY), tổng giá trị đơn MOI và kiểm tra/liệt kê mã đơn trùng lặp nếu có
- Edge case: Danh sách rỗng thì số lượng và tổng tiền đều bằng 0, không có đơn trùng lặp

### Chức năng 5 & Điều hướng Menu
- Input: Lựa chọn menu từ người dùng
- Output bình thường: Chọn chức năng tương ứng hoặc thoát an toàn khi chọn chức năng thoát
- Edge case: Nhập sai lựa chọn hoặc giá trị không hợp lệ thì thông báo lỗi và hỏi lại mà không làm sập chương trình

### Luồng chương trình (Mã giả)
```text
orders <- make_sample_orders()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: in danh sách đơn và tổng số đơn
    NGƯỢC LẠI NẾU chon == 2: nhập thông tin đơn -> kiểm tra và thêm vào cuối orders
    NGƯỢC LẠI NẾU chon == 3: dọn tại chỗ orders bằng chỉ số đọc và chỉ số ghi -> cắt dư thừa -> in thống kê dọn
    NGƯỢC LẠI NẾU chon == 4: thống kê số đơn MOI, HUY, tổng tiền và số đơn trùng lặp -> in kết quả
    NGƯỢC LẠI NẾU chon == 5: in lời chào kết thúc -> THOÁT
    NGƯỢC LẠI: in thông báo lựa chọn không hợp lệ và lặp lại