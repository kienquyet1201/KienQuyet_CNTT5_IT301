# Phân Tích & Thiết Kế — Highlands Membership CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem lịch sử và điểm
- Input: Danh sách bills
- Output bình thường: In từng hóa đơn theo định dạng <STT>. <số tiền>đ từ cũ đến mới và dòng cuối Điểm: <p> - Hạng: <hạng>
- Edge case (Bẫy 1): Danh sách rỗng thì in Chưa có hóa đơn nào. và không tính điểm hay xếp hạng

### Chức năng 2: Thêm hóa đơn
- Input: bills và số tiền hóa đơn amount
- Output bình thường: Thêm số tiền vào cuối danh sách bills, tính lại tổng điểm bằng đệ quy và in Đã thêm hóa đơn <tiền>. Điểm mới: <p>.
- Edge case (Bẫy 2 và Bẫy 3):
  - Hóa đơn dưới 10.000đ (ví dụ 5.000đ) vẫn hợp lệ nếu từ 1.000đ trở lên nhưng được 0 điểm; hóa đơn đúng 10.000đ được 1 điểm
  - Số tiền ngoài khoảng 1.000 đến 5.000.000 (999, 5000001, số âm) hoặc không phải số nguyên (15.5, abc, Enter trống) thì báo ValueError đúng thông báo Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000 và giữ nguyên danh sách

### Chức năng 3: Đếm hóa đơn lớn
- Input: bills và ngưỡng tiền threshold
- Output bình thường: Đếm đệ quy số hóa đơn có giá trị >= ngưỡng và in Có <k> hóa đơn từ <ngưỡng> trở lên.
- Edge case (Bẫy 1 và Bẫy 3):
  - Danh sách rỗng thì trả về 0; hóa đơn có giá trị đúng bằng ngưỡng cũng được tính
  - Ngưỡng <= 0 (0, -5000), số thập phân (12.5), chữ (abc) hoặc Enter trống thì báo ValueError đúng thông báo Lỗi: Ngưỡng phải là số nguyên dương

### Chức năng 4: Hóa đơn lớn nhất
- Input: bills
- Output bình thường: Tìm đệ quy hóa đơn có giá trị lớn nhất (không dùng hàm max) và in Hóa đơn lớn nhất: <tiền>
- Edge case (Bẫy 1): Danh sách rỗng thì hàm đệ quy trả về None và chương trình in Chưa có hóa đơn nào.; danh sách có 1 hóa đơn thì trả về chính hóa đơn đó

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in Cảm ơn quý khách. Hẹn gặp lại! và thoát vòng lặp
- Edge case (Bẫy 4): Nhập ngoài khoảng 1-5 (abc, 7, 2.5, Enter trống) thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại

### Luồng chương trình (Mã giả)
```text
bills <- make_bills()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: nếu rỗng in trống -> ngược lại in từng hóa đơn, tổng điểm và hạng thẻ
    NGƯỢC LẠI NẾU chon == 2: nhập số tiền -> kiểm tra nguyên từ 1.000 đến 5.000.000 -> thêm cuối và in điểm mới
    NGƯỢC LẠI NẾU chon == 3: nhập ngưỡng -> kiểm tra nguyên dương -> đếm đệ quy hóa đơn >= ngưỡng và in kết quả
    NGƯỢC LẠI NẾU chon == 4: nếu rỗng in trống -> ngược lại tìm đệ quy hóa đơn lớn nhất và in ra
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại