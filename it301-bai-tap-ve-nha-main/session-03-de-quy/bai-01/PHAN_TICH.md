# Phân Tích Lỗi — Hàm Đệ Quy Tính Điểm Thưởng Ví MoMo

## 1. Trả lời ba câu hỏi kiểm tra cho hàm streak_points hiện tại
- Câu 1 (Trường hợp cơ sở trả đúng chưa): Sai ở dòng điều kiện cơ sở (if n == 1: return 0) vì vừa bỏ sót trường hợp n == 0, vừa trả về 0 điểm cho ngày đầu tiên trong khi quy định ngày 1 phải được 100 điểm
- Câu 2 (Từ kết quả bài toán nhỏ hơn, phần ghép ra kết quả lớn đúng chưa): Sai ở dòng lệnh trả về (return streak_points(n - 1) + n) vì chỉ cộng thêm n điểm thay vì cộng thêm 100 * n điểm cho ngày thứ n
- Câu 3 (Mỗi lần gọi có tiến về trường hợp cơ sở không): Đúng với đầu vào nguyên dương n >= 1 vì mỗi bước giảm n đi 1 (n - 1) sẽ tiến tới 1, nhưng sai khi n == 0 vì giảm xuống -1 và đi xa khỏi điều kiện dừng n == 1

---

## 2. Chạy tay streak_points(3) trên mã hiện tại
- Lời gọi 1: streak_points(3) -> chưa gặp cơ sở -> gọi streak_points(2) + 3
- Lời gọi 2: streak_points(2) -> chưa gặp cơ sở -> gọi streak_points(1) + 2
- Lời gọi 3: streak_points(1) -> gặp cơ sở n == 1 -> trả về 0
- Quay lên từ streak_points(1): trả về 0 cho streak_points(2)
- Quay lên từ streak_points(2): tính 0 + 2 = 2, trả về 2 cho streak_points(3)
- Quay lên từ streak_points(3): tính 2 + 3 = 5, trả về kết quả cuối cùng là 5
- Lý do ra 5: ngày 1 bị tính sai thành 0 điểm (thay vì 100), ngày 2 chỉ cộng 2 (thay vì 200) và ngày 3 chỉ cộng 3 (thay vì 300), nên tổng thành 0 + 2 + 3 = 5

---

## 3. Phân tích lỗi khi gọi streak_points(0) và cách sửa trường hợp cơ sở
- Lời gọi tiếp theo: streak_points(0) không khớp điều kiện n == 1 nên thực hiện nhánh đệ quy và gọi streak_points(-1)
- Lý do không bao giờ gặp trường hợp cơ sở: từ 0 gọi tiếp -1, -2, -3... giá trị n ngày càng giảm về âm vô cùng nên không bao giờ chạm tới mốc n == 1, dẫn tới tràn ngăn xếp và gây lỗi RecursionError
- Cách sửa trường hợp cơ sở: đổi điều kiện dừng thành if n == 0: return 0 (hoặc if n <= 0: return 0) để bao phủ đầu vào hợp lệ nhỏ nhất là chuỗi 0 ngày được 0 điểm

---

## 4. Lỗi ở phần ghép + n và cách viết lại
- Chỗ sai so với quy định: quy định tính thưởng ghi ngày thứ k của chuỗi nhận được 100 * k điểm, nhưng mã nguồn chỉ cộng thêm n (tức 1 * n điểm, thiếu hệ số nhân 100)
- Viết lại phần ghép: return streak_points(n - 1) + 100 * n

---

## 5. Trả lời ba câu hỏi kiểm tra cho hàm count_digits hiện tại
- Câu 1 (Trường hợp cơ sở trả đúng chưa): Sai ở dòng trả về của cơ sở (if n < 10: return 0) vì số nguyên dương có 1 chữ số (từ 1 đến 9) phải có 1 chữ số chứ không phải 0 chữ số
- Câu 2 (Từ kết quả bài toán nhỏ hơn, phần ghép ra kết quả lớn đúng chưa): Đúng, mỗi lần bỏ đi 1 chữ số tận cùng bằng phép chia lấy nguyên n // 10 thì cộng thêm 1 vào kết quả (1 + count_digits(n // 10))
- Câu 3 (Mỗi lần gọi có tiến về trường hợp cơ sở không): Đúng, với số nguyên dương n >= 10 thì n // 10 luôn nhỏ hơn n và giảm dần cho tới khi nhỏ hơn 10
- Kết luận: Số có một chữ số phải trả về 1 (sửa thành if n < 10: return 1)

---

## 6. Số lần gọi đệ quy và độ phức tạp thời gian của streak_points(n)
- Số lần gọi đệ quy: với đầu vào n >= 0, hàm thực hiện 1 lời gọi ban đầu streak_points(n) và n lời gọi đệ quy nối tiếp từ n - 1 giảm dần về 0 (tổng cộng n + 1 lần gọi hàm)
- Độ phức tạp thời gian (Big-O): O(n) vì mỗi bước gọi hàm chỉ thực hiện phép trừ, phép nhân và phép cộng tốn thời gian hằng số O(1), lặp lại tuyến tính theo n

---

## 7. Ba bộ dữ liệu thử cho mỗi hàm

### Hàm streak_points(n)
| Bộ thử | Đầu vào n | Ý nghĩa kiểm thử | Kết quả mong đợi |
| :--- | :---: | :--- | :---: |
| Bộ 1 | 0 | Đầu vào hợp lệ nhỏ nhất (chưa điểm danh ngày nào) | 0 |
| Bộ 2 | 1 | Chuỗi 1 ngày đầu tiên | 100 |
| Bộ 3 | 7 | Chuỗi nhiều ngày liên tiếp | 2800 |

### Hàm count_digits(n)
| Bộ thử | Đầu vào n | Ý nghĩa kiểm thử | Kết quả mong đợi |
| :--- | :---: | :--- | :---: |
| Bộ 1 | 7 | Đầu vào nhỏ nhất dạng 1 chữ số | 1 |
| Bộ 2 | 45000 | Số nguyên dương có nhiều chữ số | 5 |
| Bộ 3 | 1250000 | Số tiền lớn hàng triệu đồng | 7 |
