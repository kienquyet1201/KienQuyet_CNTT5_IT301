# Phân Tích & Thiết Kế — J&T Waybill Check CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Kiểm tra mã vận đơn (Menu phụ)
- Input: Lựa chọn menu phụ (1 kiểm tra một mã, 2 tính chữ số kiểm tra) và chuỗi mã vận đơn hoặc 9 chữ số đầu
- Output bình thường:
  - Chọn 1: làm sạch mã bằng hàm đệ quy clean (bỏ dấu cách, gạch ngang, viết hoa), kiểm tra dạng JT + 10 chữ số và tổng Luhn chia hết cho 10 -> in Mã <mã> hợp lệ. hoặc Mã <mã> sai chữ số kiểm tra.
  - Chọn 2: nhập 9 chữ số đầu, tính chữ số kiểm tra Luhn thứ 10 để tổng chia hết cho 10 -> in Mã đầy đủ: JT<10 chữ số>
- Edge case (Bẫy 1, Bẫy 2, Bẫy 3, Bẫy 5):
  - Mã gõ thừa dấu cách, gạch ngang, chữ thường (jt 8402-1937-52) được làm sạch thành JT8402193752
  - Chuỗi rỗng, thiếu/thừa chữ số, không bắt đầu bằng JT hoặc có chữ cái trong phần số -> in Lỗi: Mã vận đơn phải gồm JT và 10 chữ số
  - Chọn menu phụ ngoài 1-2 -> in Lựa chọn không hợp lệ. và quay lại menu chính

### Chức năng 2: Nhận đơn
- Input: Danh sách parcels, mã vận đơn và tên người nhận
- Output bình thường: Làm sạch mã, kiểm tra đúng dạng, kiểm tra Luhn, kiểm tra chưa nhận trước đó và tên người nhận không rỗng -> thêm đơn vào danh sách và in xác nhận
- Edge case (Bẫy 2 và Bẫy 4):
  - Mã sai định dạng -> báo Lỗi: Mã vận đơn phải gồm JT và 10 chữ số
  - Mã sai chữ số kiểm tra -> báo Lỗi: Mã vận đơn sai chữ số kiểm tra
  - Mã đã nhận trước đó hoặc người nhận bỏ trống -> ném ValueError đúng thông báo trong docstring của receive và giữ nguyên danh sách

### Chức năng 3: Kiểm tra lô mã của đối tác
- Input: Chuỗi gồm nhiều mã cách nhau bởi dấu phẩy
- Output bình thường: Tách danh sách mã, dùng hàm đệ quy invalid_codes lọc ra các mã không hợp lệ (giữ đúng thứ tự gốc) -> in Hợp lệ <a>/<n> mã. và dòng Mã sai: ...
- Edge case (Bẫy 3): Lô rỗng (0 mã) hoặc tất cả các mã đều hợp lệ (không có mã sai) thì chỉ in Hợp lệ <a>/<n> mã. và không in dòng Mã sai

### Chức năng 4: Xem đơn đã nhận
- Input: Danh sách parcels
- Output bình thường: In danh sách các đơn đã nhận theo định dạng chuẩn kèm tổng số đơn
- Edge case: Danh sách rỗng thì thông báo chưa có đơn nào

### Chức năng 5 & Điều hướng Menu chính
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in lời chào kết thúc ca làm việc và thoát vòng lặp
- Edge case (Bẫy 5): Nhập ngoài khoảng 1-5 (abc, 7, 2.5, Enter trống) thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại

### Luồng chương trình (Mã giả)
```text
parcels <- make_parcels()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU_CHÍNH()
    chon <- NHẬP().strip()
    NẾU chon == 1: hiện menu phụ 1-2 -> làm sạch mã, kiểm tra định dạng + Luhn hoặc tính chữ số kiểm tra
    NGƯỢC LẠI NẾU chon == 2: nhập mã và người nhận -> kiểm tra hợp lệ, Luhn, không trùng -> thêm đơn (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: nhập chuỗi lô mã -> tách dấu phẩy -> lọc đệ quy invalid_codes -> in số mã hợp lệ và mã sai (nếu có)
    NGƯỢC LẠI NẾU chon == 4: in toàn bộ danh sách đơn đã nhận trong parcels
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại