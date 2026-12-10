# Phân Tích Lỗi — Nút Bài Trước và Bài Tiếp Theo Trình Phát Zing MP3

## 1. Vị trí current sau play_first() và next_song(), và hành vi của prev_song() hiện tại
- Sau khi chạy play_first(), current trỏ tới ZM001. Sau khi chạy tiếp next_song(), current dời sang node kế tiếp là ZM002.
- Trong mã hiện tại, phương thức prev_song() đang gán nhầm self.current = self.current.next, tức là đi theo liên kết next thay vì prev, khiến con trỏ nhảy sang bài phía sau là ZM003 thay vì lùi về ZM001.

---

## 2. Sửa dòng lệnh trong prev_song để lùi đúng chiều
- Đổi dòng lệnh gán con trỏ bên trong prev_song() từ self.current = self.current.next thành self.current = self.current.prev để con trỏ đi ngược về bài đứng ngay trước bài hiện tại.

---

## 3. Phân tích lần bấm Bài trước thứ hai và lỗi AttributeError
- Trước lần bấm prev_song() thứ hai của mã hiện tại, current đang đứng ở node cuối cùng là ZM003 (do lần bấm thứ nhất đã nhảy nhầm từ ZM002 sang ZM003).
- Vì ZM003 là bài cuối danh sách nên thuộc tính ZM003.next mang giá trị None; sau khi thực hiện câu lệnh self.current = self.current.next, biến self.current nhận giá trị None.
- Ngay ở dòng return tiếp theo, chương trình cố truy cập self.current.value trên giá trị None nên Python phát sinh lỗi AttributeError: NoneType object has no attribute value.

---

## 4. Hậu quả sau lỗi và lý do phải kiểm tra biên trước khi dời current
- Sau khi gán self.current = None, trình phát đã hoàn toàn mất dấu bài hát đang phát hiện tại (không thể biết trước đó người nghe đang đứng ở ZM003 hay bất kỳ bài nào khác).
- Do đó, bắt buộc phải kiểm tra điều kiện biên trước khi dời current: nếu đã chạm biên thì giữ nguyên self.current tại node hiện tại và trả về thông báo cảnh báo, tuyệt đối không gán self.current thành None.

---

## 5. Điều kiện nhận biết bài cuối và bài đầu chỉ dùng current
- Đang ở bài cuối danh sách phát: self.current.next is None (không còn node nào đứng phía sau node hiện tại).
- Đang ở bài đầu danh sách phát: self.current.prev is None (không còn node nào đứng phía trước node hiện tại).

---

## 6. Trạng thái của trình phát mới mở và lỗi khi gọi next_song()
- Với một trình phát mới mở (Player()), thuộc tính self.current có giá trị là None (chưa phát bài nào).
- Khi gọi next_song() trên mã hiện tại, chương trình báo lỗi AttributeError: NoneType object has no attribute next ngay tại dòng lệnh self.current = self.current.next vì truy cập thuộc tính .next trên None.

---

## 7. Hành vi của play_first() khi danh sách trống và cách sửa
- Trong mã hiện tại, khi danh sách chưa có bài nào thì self.head là None; lệnh self.current = self.head gán self.current thành None, sau đó dòng return cố đọc self.current.value nên gây ra lỗi AttributeError: NoneType object has no attribute value.
- Cách sửa: kiểm tra if self.head is None: return Danh sách phát đang trống. ngay đầu phương thức play_first() trước khi gán self.current và trả về tên bài hát.

---

## 8. Độ phức tạp thời gian của mỗi lần bấm nút trên danh sách liên kết đôi và đơn
- Trên danh sách liên kết đôi (có cả con trỏ prev và next): mỗi lần bấm nút Bài tiếp theo hoặc Bài trước chỉ tốn đúng 1 bước cập nhật tham chiếu (độ phức tạp O(1)), bất kể danh sách phát có 3 bài hay 3.000 bài.
- Nếu danh sách phát là danh sách liên kết đơn (chỉ có con trỏ next, không có prev): nút Bài trước sẽ tốn tới n - 1 bước (độ phức tạp O(n)) trong trường hợp đứng ở cuối danh sách, vì node hiện tại không có liên kết trỏ ngược nên buộc phải duyệt tuần tự từ head đi tới node đứng ngay trước current.