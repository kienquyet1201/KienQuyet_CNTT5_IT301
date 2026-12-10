# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách (Toàn bộ) | Menu `"1"`, menu phụ `"1"` (`str`) | `KH101 -> KH102 -> ... -> None` và `Tổng: <n> khách` | Danh sách trống: `None` và `Tổng: 0 khách`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 1. Xem danh sách (Trang 3 khách) | Menu `"1"`, menu phụ `"2"`, vị trí bắt đầu (`str`) | Tối đa 3 dòng `<pos>. <mã>` (vd: `4. KH104`, `5. KH105`) | Trang cuối (`n - 1`): chỉ in 2 khách.<br>Vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>`.<br>Danh sách trống: `Lỗi: Danh sách đặt cọc đang trống` |
| 2. Khách đặt cọc | Menu `"2"`, mã khách (`str`, vd: `"kh106"`) | `Đã nhận cọc của KH106, vị trí <n>.` | Mã sai dạng: `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>Mã đã có: `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | Menu `"3"`, mã khách (`str`), vị trí (`str`) | `Đã chèn <mã> vào vị trí <pos>.` | Kiểm tra mã trước vị trí (sai cả hai báo lỗi mã).<br>Vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n+1>`. |
| 4. Hủy suất theo vị trí | Menu `"4"`, vị trí (`str`) | `Đã hủy suất của <mã> ở vị trí <pos>.` | Danh sách trống: `Lỗi: Danh sách đặt cọc đang trống`<br>Vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>`. |
| 5. Thoát | Menu `"5"` (`str`) | `Tạm biệt!` (kết thúc vòng lặp) | Menu chính ngoài `1-5`: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `customers = make_list()` (`KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None`).
2. Lặp `while True`:
   - In menu chính (`show_menu()`), đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `choice == "1"`: in menu phụ (`1. Toàn bộ  2. Một trang 3 khách`), đọc `sub`.
     - `sub == "1"`: in `customers.to_text()` và `Tổng: {customers.count()} khách`.
     - `sub == "2"`: nhập `start_text`, gọi `page(customers, start_text)` trong `try/except ValueError` và in từng dòng `<pos>. <mã>`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - `choice == "2"`: nhập mã khách, gọi `deposit(customers, text)` trong `try/except ValueError`.
   - `choice == "3"`: nhập mã khách và vị trí, gọi `prioritize(customers, text, pos_text)` trong `try/except ValueError`.
   - `choice == "4"`: nhập vị trí, gọi `cancel_at(customers, pos_text)` trong `try/except ValueError`.
   - `choice == "5"`: in `Tạm biệt!` và `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ.`.
3. Mọi `ValueError` đều được bắt và in `Lỗi: <thông báo>`, chương trình không dừng đột ngột.

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách ban đầu (`n = 3`):
```text
head                    tail
 ↓                       ↓
[KH101] -> [KH102] -> [KH103] -> None