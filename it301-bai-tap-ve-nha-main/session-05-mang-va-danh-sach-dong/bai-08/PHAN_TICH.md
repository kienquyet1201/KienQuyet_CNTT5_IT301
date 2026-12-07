# Phân Tích Lỗi — Công Cụ Ước Lượng Chi Phí Thao Tác Trên Hàng Đơn GrabFood

## 1. Minh họa tham chiếu phải dịch trên list 6 phần tử và đối chiếu công thức hiện tại

Danh sách mẫu 6 phần tử: chỉ số 0 là A, chỉ số 1 là B, chỉ số 2 là C, chỉ số 3 là D, chỉ số 4 là E, chỉ số 5 là F (n = 6)

### Vẽ các tham chiếu phải dịch qua từng thao tác
- pop(0) trên [A, B, C, D, E, F]:
  - Xóa phần tử ở chỉ số 0 (A)
  - Các phần tử dịch trái 1 ô: B (1 -> 0), C (2 -> 1), D (3 -> 2), E (4 -> 3), F (5 -> 4)
  - Số tham chiếu phải dịch: 5 (đúng theo quy tắc n - i - 1 = 6 - 0 - 1 = 5)
- pop(5) trên [A, B, C, D, E, F]:
  - Xóa phần tử ở chỉ số 5 (F, phần tử cuối)
  - Không có phần tử nào đứng sau chỉ số 5 nên không có phần tử nào dịch chuyển
  - Số tham chiếu phải dịch: 0 (đúng theo quy tắc n - i - 1 = 6 - 5 - 1 = 0)
- insert(0, x) trên [A, B, C, D, E, F]:
  - Chèn x vào đầu (chỉ số 0)
  - Tất cả 6 phần tử dịch phải 1 ô: A (0 -> 1), B (1 -> 2), C (2 -> 3), D (3 -> 4), E (4 -> 5), F (5 -> 6)
  - Số tham chiếu phải dịch: 6 (đúng theo quy tắc n - i = 6 - 0 = 6)
- insert(6, x) trên [A, B, C, D, E, F]:
  - Chèn x vào cuối (chỉ số 6)
  - Không có phần tử nào sau vị trí chèn phải dịch chuyển
  - Số tham chiếu phải dịch: 0 (đúng theo quy tắc n - i = 6 - 6 = 0)

### Đối chiếu với công thức trong mã hiện tại
- Mã hiện tại tính pop với công thức n - i thay vì n - i - 1 nên lệch thêm +1 tham chiếu ở mọi chỉ số hợp lệ (ví dụ pop(0) ra 6 thay vì 5)
- Mã hiện tại tính insert với công thức n - i - 1 thay vì n - i nên lệch thiếu -1 tham chiếu ở mọi vị trí chèn hợp lệ (ví dụ insert(2, x) ra 3 thay vì 4)

---

## 2. Phân tích pop(-1) và insert(99, x)

### Mã hiện tại tính pop(-1) thế nào và cách đổi chỉ số âm
- Với n = 6 và i = -1, mã hiện tại kiểm tra điều kiện -6 <= -1 < 6 (thỏa mãn) rồi tính n - i = 6 - (-1) = 7, dẫn tới kết quả sai là 7 (vô lý vì xóa phần tử cuối không phải dịch phần tử nào)
- Trước khi áp công thức cho chỉ số âm i (với -n <= i < 0), cần quy đổi i sang chỉ số dương tương đương theo công thức i = i + n; với i = -1 và n = 6 thì i = -1 + 6 = 5, sau đó áp dụng n - i - 1 = 6 - 5 - 1 = 0

### Vì sao insert(99, x) ra số âm và kết quả sau khi kẹp chỉ số
- Mã hiện tại kẹp chỉ số i > n về n nhưng lại dùng công thức sai n - i - 1 (6 - 6 - 1 = -1), khiến kết quả ra số âm -1
- Khi kẹp chỉ số insert đúng chuẩn list.insert: nếu i < 0 thì i = max(0, i + n), nếu i > n thì i = n; với insert(99, x) trên n = 6 thì i được kẹp về 6, áp dụng công thức n - i = 6 - 6 = 0 tham chiếu phải dịch

---

## 3. Phân tích queue_cost và công thức đóng khi k = n

### Vì sao queue_cost của mã hiện tại lớn gần gấp đôi kết quả đúng
- Mã hiện tại tính k * shift_cost(pop, n, 0) (vừa dùng công thức sai n - i = 6 cho mỗi lần pop(0), vừa giữ nguyên kích thước n cố định ở mọi bước thay vì giảm dần sau mỗi lần lấy khỏi đầu hàng)
- Thực tế, sau mỗi lần pop(0), hàng đợi ngắn đi 1 người nên lần phục vụ thứ t (t tính từ 0, 1, ..., k - 1) chỉ còn n - t phần tử và chỉ dịch (n - t) - 1 = n - t - 1 tham chiếu

### Công thức đóng tổng số tham chiếu dịch khi phục vụ hết hàng (k = n)
- Tổng số tham chiếu dịch khi phục vụ hết n người đầu hàng là:
  (n - 1) + (n - 2) + ... + 1 + 0 = n * (n - 1) / 2
- Kiểm tra với n = 200.000: 200000 * 199999 / 2 = 19999900000 tham chiếu (mã cũ tính ra 40000000000, gấp đôi kết quả đúng)

---

## 4. So sánh hai cách phục vụ hàng 200.000 người và độ phức tạp Big-O

| Tiêu chí | Phục vụ liên tiếp bằng pop(0) | Đảo hàng một lần rồi phục vụ bằng pop() |
| :--- | :--- | :--- |
| Tổng số tham chiếu phải dịch | 19999900000 (xấp xỉ 2 * 10^10 lần dịch chuyển) | Khoảng 200000 bước đảo chiều (mỗi lần pop() ở cuối tốn 0 lần dịch chuyển) |
| Độ phức tạp thời gian (Big-O) | O(n^2) | O(n) |
| Độ phức tạp không gian phụ (Big-O) | O(1) (nếu đảo tại chỗ) hoặc O(n) (nếu tạo bản sao đảo ngược) | O(1) (nếu đảo tại chỗ) hoặc O(n) (nếu tạo list đảo ngược) |

- Kết luận: Đảo hàng một lần rồi pop() ở cuối giúp giảm chi phí từ bậc hai O(n^2) xuống tuyến tính O(n), tiết kiệm hàng chục tỷ phép dịch tham chiếu khi n = 200.000

---

## 5. Bốn bộ dữ liệu thử và kết quả mong đợi

| Bộ dữ liệu thử | Lời gọi hàm | Kết quả mong đợi |
| :--- | :--- | :--- |
| List rỗng | shift_cost(pop, 0, 0) | Báo ValueError với thông báo chỉ số không hợp lệ |
| Chỉ số -n | shift_cost(pop, 6, -6) | 5 (vì -6 đổi thành chỉ số 0, dịch 6 - 0 - 1 = 5 tham chiếu) |
| Insert với chỉ số rất âm | shift_cost(insert, 6, -99) | 6 (vì -99 kẹp về chỉ số 0, dịch 6 - 0 = 6 tham chiếu) |
| k lớn hơn n | queue_cost(5, 10) | 10 (chỉ phục vụ tối đa 5 người đầu hàng: 4 + 3 + 2 + 1 + 0 = 10) |