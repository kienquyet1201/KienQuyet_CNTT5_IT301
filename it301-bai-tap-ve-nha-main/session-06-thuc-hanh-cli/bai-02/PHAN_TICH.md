# Phân Tích & Thiết Kế — CGV Seat Map CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem sơ đồ ghế
- Input: Danh sách hai chiều hall (R hàng x C cột)
- Output bình thường: Vẽ sơ đồ ghế qua hàm có sẵn render(hall) và in dòng cuối Còn trống <a>/<n> ghế với a là tổng số ghế có ký tự chấm (.) và n = R * C
- Edge case: Toàn bộ ghế đã đặt hết thì in Còn trống 0/<n> ghế; toàn bộ trống thì in Còn trống <n>/<n> ghế

### Chức năng 2: Đặt ghế
- Input: hall và chuỗi tên ghế (ví dụ C5, a5)
- Output bình thường: Chuẩn hóa tên ghế bằng parse_seat (loại bỏ khoảng trắng thừa, viết hoa), kiểm tra ghế đang trống (.), cập nhật hall[r][c] thành X và in Đã đặt ghế <GHẾ>.
- Edge case (Bẫy 1, Bẫy 2, Bẫy 3):
  - Bẫy 1 (Các hàng độc lập): Đặt một ghế hàng A không được làm đổi hàng khác
  - Bẫy 2 (Tên ghế sai): 5B, CC5, chuỗi rỗng -> Lỗi: Ghế không hợp lệ; F1, A11, A0 -> Lỗi: Ghế ngoài phòng chiếu
  - Bẫy 3 (Đặt trùng): Ghế đã có người đặt -> Lỗi: Ghế <GHẾ> đã có người đặt và giữ nguyên sơ đồ

### Chức năng 3: Hủy ghế
- Input: hall và chuỗi tên ghế
- Output bình thường: Chuẩn hóa tên ghế bằng parse_seat, kiểm tra ghế đang được đặt (X), cập nhật hall[r][c] thành dấu chấm (.) và in Đã hủy ghế <GHẾ>.
- Edge case (Bẫy 2 và Bẫy 3):
  - Tên ghế sai hoặc ngoài phòng chiếu báo đúng thông báo lỗi tương ứng như chức năng đặt ghế
  - Ghế đang trống (.) báo Lỗi: Ghế <GHẾ> chưa được đặt và giữ nguyên sơ đồ

### Chức năng 4: Tìm ghế ngồi cùng nhau
- Input: hall và số người k (số nguyên từ 1 đến 10)
- Output bình thường: Duyệt lần lượt từ hàng đầu (A) tới hàng cuối, trong mỗi hàng duyệt một lượt từ trái sang phải đếm chuỗi ghế trống liên tiếp; ngay khi đạt k ghế liền nhau thì trả về (ghế đầu, ghế cuối) và in Gợi ý: <ghế đầu> đến <ghế cuối>; nếu không tìm thấy ở hàng nào thì in Không còn đủ ghế liền nhau.
- Edge case (Bẫy 4 và Bẫy 5):
  - Bẫy 4 (Khối ghế ở biên): Khối đúng bằng cả hàng (10 người, hàng B); khối nằm cuối hàng; không đủ ghế
  - Bẫy 5 (Nhập sai): Số người ngoài 1-10 -> Lỗi: Số người phải là số nguyên từ 1 đến 10

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in lời chào kết thúc và thoát vòng lặp
- Edge case (Bẫy 5): Nhập ngoài khoảng 1-5 (abc, 7, 2.5, Enter trống) -> Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

### Luồng chương trình (Mã giả)
```text
hall <- make_sample_hall()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: gọi render(hall) -> tính free_count(hall) -> in Còn trống a/n ghế
    NGƯỢC LẠI NẾU chon == 2: nhập tên ghế -> gọi book(hall, ghe) -> in Đã đặt ghế (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: nhập tên ghế -> gọi cancel(hall, ghe) -> in Đã hủy ghế (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 4: nhập số người k -> kiểm tra nguyên từ 1 đến 10 -> gọi find_block(hall, k) -> in gợi ý hoặc hết chỗ
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại