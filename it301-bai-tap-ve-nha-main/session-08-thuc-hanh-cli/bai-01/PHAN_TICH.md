# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Lựa chọn `"1"` (`str`) | `VP001 -> VP002 -> ... -> None` và `Đang chờ: <n> khách` | Hàng trống: `None` và `Đang chờ: 0 khách` |
| 2. Lấy số | Lựa chọn `"2"` (`str`) | `Đã cấp số VPxxx. Phía trước có <k> khách.` | Hàng trống (hoặc sau khi gọi hết): cấp số tiếp theo theo `issued`, `Phía trước có 0 khách.` |
| 3. Gọi khách tiếp theo | Lựa chọn `"3"` (`str`) | `Mời khách số VPxxx đến quầy.` | Hàng trống (Bẫy 3): `Không còn khách trong hàng chờ.` (không dừng chương trình) |
| 4. Tra vị trí | Lựa chọn `"4"` (`str`), số thứ tự (`str`, vd: `"vp003"`) | `VP003 đang ở vị trí <p>, còn <p-1> khách phía trước.` | Sai định dạng: `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`<br>Không có trong hàng: `Lỗi: Không có số VPxxx trong hàng chờ` |
| 5. Khách bỏ về | Lựa chọn `"5"` (`str`), số thứ tự (`str`, vd: `"VP005"`) | `Đã xóa số VP005 khỏi hàng chờ.` | Sai định dạng: `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`<br>Không có trong hàng: `Lỗi: Không có số VPxxx trong hàng chờ` |
| 6. Thoát | Lựa chọn `"6"` (`str`) | `Tạm biệt!` (kết thúc vòng lặp) | Chọn ngoài `1-6` (Bẫy 4): `Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ mẫu `line = make_line()` (`VP001 -> VP002 -> VP003 -> VP004 -> None`, `issued = 4`).
2. Vào vòng lặp `while True`:
   - In menu 6 chức năng (`show_menu()`).
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Nếu `choice == "1"`: in `line.to_text()` và `Đang chờ: {line.count()} khách`.
   - Nếu `choice == "2"`: gọi `take_ticket(line)`, in số vừa cấp và `line.count() - 1` khách phía trước.
   - Nếu `choice == "3"`: gọi `call_next(line)` trong `try/except IndexError`; nếu rỗng in `Không còn khách trong hàng chờ.`.
   - Nếu `choice == "4"`: nhập số thứ tự, gọi `position(line, text)` trong `try/except ValueError`; nếu lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: nhập số thứ tự, gọi `leave(line, text)` trong `try/except ValueError`; nếu lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "6"`: in `Tạm biệt!` và `break`.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ và lặp lại.

## 3. Sơ đồ head, tail sau từng thao tác

**Khởi tạo (`make_line()`, `issued = 4`):**
```text
head                                        tail
 ↓                                           ↓
[VP001] -> [VP002] -> [VP003] -> [VP004] -> None