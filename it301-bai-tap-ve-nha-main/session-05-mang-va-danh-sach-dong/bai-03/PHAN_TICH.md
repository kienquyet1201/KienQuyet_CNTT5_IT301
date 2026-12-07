# Phân Tích Lỗi — Hàng Chờ Đặt Xe GrabCar Tại Sân Bay

## 1. Chạy tay kịch bản trên mã hiện tại và nguyên nhân sai thứ tự phục vụ

### Diễn biến nội dung hàng đợi self._items qua từng thao tác
- Khởi tạo q = RideQueue(): self._items = []
- Vòng lặp join YC01, YC02, YC03, YC04: self._items = [YC01, YC02, YC03, YC04]
- Gọi q.serve() lần 1: pop() lấy phần tử cuối là YC04, còn lại [YC01, YC02, YC03]
- Gọi q.serve() lần 2: pop() lấy phần tử cuối là YC03, còn lại [YC01, YC02]
- Gọi q.position(YC04): gọi self._items.index(YC04) trên [YC01, YC02] -> không tìm thấy YC04 nên ném ngoại lệ ValueError và dừng chương trình ngay tại đây

### Thao tác làm sai thứ tự phục vụ
- Phương thức serve() đang dùng self._items.pop() (lấy phần tử ở cuối danh sách theo kiểu ngăn xếp LIFO), làm người đặt sau cùng bị phục vụ trước trong khi quy định hàng chờ phải phục vụ người đặt trước ở đầu danh sách (FIFO)

---

## 2. Sửa lại serve() và đánh giá chi phí Big-O theo quy mô hàng đợi

### Cách viết lại serve()
- Nếu self._items rỗng thì trả về None; ngược lại trả về self._items.pop(0) để lấy và xóa yêu cầu đứng đầu hàng

### Chi phí Big-O của thao tác list đã dùng
- Thao tác self._items.pop(0) có độ phức tạp thời gian là O(n), vì sau khi lấy phần tử ở chỉ số 0, Python phải dịch chuyển toàn bộ n - 1 tham chiếu còn lại sang trái một ô

### Đánh giá thực tế theo số lượng hành khách
- Với hàng 300 người (giờ cao điểm sân bay): số lần dịch chuyển tối đa là 299 tham chiếu, mất chưa tới vài micro-giây nên hoàn toàn mượt mà và không làm chậm hay sập màn hình quầy
- Với hàng 200.000 người: mỗi lần phục vụ một khách phải dồn gần 200.000 tham chiếu; nếu phục vụ hết toàn bộ hàng đợi sẽ tốn tổng cộng khoảng n * (n - 1) / 2 phép dời (tương đương gần 20 tỷ bước, độ phức tạp O(n^2)), gây trễ rõ rệt và lúc này nên chuyển sang dùng collections.deque với popleft() đạt O(1)

---

## 3. Phân tích lỗi ở phương thức position(code)
- Lý do trả về số nhỏ hơn thực tế 1 đơn vị: phương thức self._items.index(code) trả về chỉ số mảng bắt đầu từ 0 (người đứng đầu có chỉ số 0), trong khi quy định hiển thị số thứ tự cho hành khách đếm từ 1 nên phải cộng thêm 1 (index + 1)
- Khi mã không có trong hàng: self._items.index(code) ném ngoại lệ ValueError thay vì trả về None; cần kiểm tra if code not in self._items: return None trước khi gọi index

---

## 4. Phân tích lỗi ở phương thức cancel(code) và cách sửa
- Khi nào cancel báo lỗi: khi gọi self._items.remove(code) với một mã không tồn tại trong self._items (chưa từng đặt hoặc đã được phục vụ/hủy trước đó), Python ném ngoại lệ ValueError
- Cách sửa để trả False: kiểm tra if code not in self._items: return False trước khi gọi self._items.remove(code), nếu có thì xóa và trả về True

---

## 5. Số phần tử xét trong trường hợp xấu nhất của position và cancel
- Với position(code): trong trường hợp xấu nhất (mã nằm ở cuối hàng hoặc không có trong hàng), cả bước kiểm tra code in self._items lẫn self._items.index(code) đều duyệt tuần tự từ đầu đến cuối danh sách, xét tối đa n phần tử (độ phức tạp O(n))
- Với cancel(code): trong trường hợp xấu nhất (mã nằm ở cuối hàng thì duyệt n phần tử để tìm rồi xóa; mã nằm ở đầu hàng thì tìm 1 phần tử nhưng remove phải dồn n - 1 phần tử phía sau sang trái; mã không tồn tại thì duyệt n phần tử để kiểm tra), thao tác đều xử lý tối đa n phần tử (độ phức tạp O(n))

---

## 6. Bốn bộ dữ liệu thử cho RideQueue

| Bộ thử | Trạng thái hàng trước thao tác | Thao tác gọi | Kết quả mong đợi |
| :--- | :--- | :--- | :--- |
| Bộ 1: Hàng rỗng | [] | q.serve() và q.position(YC01) | serve() trả về None, position(YC01) trả về None, không báo lỗi |
| Bộ 2: Hủy mã không có | [YC01, YC02] | q.cancel(YC99) | Trả về False và hàng giữ nguyên [YC01, YC02] |
| Bộ 3: Mã đứng đầu | [YC01, YC02, YC03] | q.position(YC01) rồi q.serve() | position(YC01) trả về 1, serve() trả về YC01, hàng còn [YC02, YC03] |
| Bộ 4: Mã đứng cuối | [YC01, YC02, YC03] | q.position(YC03) rồi q.cancel(YC03) | position(YC03) trả về 3, cancel(YC03) trả về True, hàng còn [YC01, YC02] |