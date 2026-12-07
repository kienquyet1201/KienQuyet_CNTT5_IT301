# Phân Tích & Thiết Kế — J&T Waybill Check CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Kiểm tra mã vận đơn (Menu phụ)
- Input: Lựa chọn menu phụ (1 kiểm tra một mã, 2 tính chữ số kiểm tra) và chuỗi mã vận đơn hoặc 9 chữ số đầu
- Output bình thường:
  - Chọn 1: chuẩn hóa mã bằng normalize (bỏ dấu cách, gạch ngang, viết hoa), kiểm tra dạng JT + 10 chữ số và tổng Luhn chia hết cho 10 -> in Mã <mã> hợp lệ. hoặc Mã <mã> sai chữ số kiểm tra.
  - Chọn 2: nhập 9 chữ số đầu, gọi check_digit tính chữ số kiểm tra thứ 10 để tổng Luhn chia hết cho 10 -> in Mã đầy đủ: JT<10 chữ số>
- Edge case: Mã thừa dấu cách/gạch ngang/chữ thường được chuẩn hóa sạch; chuỗi rỗng hoặc sai định dạng JT + 10 số thì báo lỗi; chọn menu phụ ngoài 1-2 thì báo không hợp lệ

### Chức năng 2: Nhận đơn
- Input: Danh sách parcels, mã vận đơn và tên người nhận
- Output bình thường: Chuẩn hóa mã bằng normalize, kiểm tra is_valid, kiểm tra chưa trùng và người nhận không rỗng -> thêm đơn vào danh sách và in xác nhận
- Edge case: Mã sai định dạng, sai chữ số kiểm tra, mã đã nhận hoặc người nhận bỏ trống thì ném ValueError đúng thông báo và giữ nguyên danh sách

### Chức năng 3: Kiểm tra lô mã của đối tác
- Input: Chuỗi gồm nhiều mã cách nhau bởi dấu phẩy
- Output bình thường: Tách danh sách mã, dùng hàm đệ quy invalid_codes lọc các mã không hợp lệ (giữ nguyên thứ tự gốc) -> in Hợp lệ <a>/<n> mã. và dòng Mã sai: ...
- Edge case: Lô rỗng hoặc không có mã sai thì chỉ in dòng tổng hợp, không in dòng Mã sai

### Chức năng 4: Xem đơn đã nhận
- Input: Danh sách parcels
- Output bình thường: In danh sách đơn đã nhận kèm tổng số đơn
- Edge case: Danh sách rỗng thì thông báo chưa có đơn nào

### Chức năng 5 & Điều hướng Menu chính
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in lời chào tạm biệt và thoát vòng lặp
- Edge case: Nhập ngoài khoảng 1-5 thì báo không hợp lệ và hỏi lại

### Luồng chương trình (Mã giả)
```text
parcels <- make_parcels()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU_CHÍNH()
    chon <- NHẬP().strip()
    NẾU chon == 1: hiện menu phụ 1-2 -> normalize mã, kiểm tra is_valid hoặc tính check_digit
    NGƯỢC LẠI NẾU chon == 2: nhập mã và người nhận -> gọi receive thêm đơn (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: nhập lô mã -> tách dấu phẩy -> lọc đệ quy invalid_codes -> in kết quả
    NGƯỢC LẠI NẾU chon == 4: in toàn bộ danh sách đơn đã nhận trong parcels
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại
