# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé | Mã vé dạng chuỗi | `Mời vào, ghế <ghế>.` | Vé lạ: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`; vé quét lại: `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` |
| 2. Hoàn vé | Mã vé dạng chuỗi | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | Vé đã quét: `Lỗi: Vé đã quét, không hoàn được`; vé lạ hoặc đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>` |
| 3. Thống kê | Chọn `1` hoặc `2` trong menu phụ | `1`: dòng số khách đã vào; `2`: danh sách vé chưa vào theo thứ tự bán | Chọn sai: `Lựa chọn không hợp lệ.`; tất cả đã vào: `Chưa vào: không có` |
| 4. Thoát | Chọn `4` | `Đã vào k/n khách. Đóng cửa phòng chiếu!` rồi kết thúc | Chọn ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| Mã vé | Chuỗi nhập; `LT1001` hoặc ` lt1001 ` | Chuẩn hóa bằng `strip()` và `upper()` | Không tồn tại hoặc đã bị hoàn: báo vé không thuộc suất chiếu |

## 2. Luồng chương trình

1. Tạo `tickets = make_show()` và `scanned = set()`.
2. Lặp menu chính; đọc lựa chọn `1-4`.
3. Chức năng `1`:
   - Chuẩn hóa mã vé.
   - Tra cứu trực tiếp trong dict `tickets`.
   - Nếu mã không tồn tại, báo vé không thuộc suất chiếu.
   - Nếu mã đã có trong set `scanned`, báo vé đã quét kèm ghế.
   - Ngược lại thêm mã vào `scanned` và cho khách vào.
4. Chức năng `2`:
   - Chuẩn hóa mã vé.
   - Nếu mã có trong `scanned`, cấm hoàn.
   - Nếu mã không có trong `tickets`, báo không thuộc suất chiếu.
   - Ngược lại lấy ghế bằng `pop()` khỏi dict `tickets`.
5. Chức năng `3`:
   - Chọn `1` để lấy số vé đã quét trên tổng vé còn lại.
   - Chọn `2` để duyệt dict theo thứ tự bán và lấy vé chưa có trong set.
6. Chức năng `4` in dòng đã vào và kết thúc.

Mã giả:

```text
tickets <- make_show()
scanned <- set()
lặp:
    in_menu()
    choice <- đọc()
    nếu choice == 1:
        code <- chuẩn_hóa(đọc_mã())
        nếu code không trong tickets: báo vé không thuộc suất
        nếu code trong scanned: báo vé đã quét
        ngược lại: scanned.add(code); cho vào
    nếu choice == 2:
        code <- chuẩn_hóa(đọc_mã())
        nếu code trong scanned: báo vé đã quét, không hoàn được
        nếu code không trong tickets: báo không thuộc suất
        ngược lại: tickets.pop(code); trả ghế
    nếu choice == 3:
        subchoice <- đọc(1-2)
        nếu 1: in Đã vào len(scanned)/len(tickets) khách
        nếu 2: in vé trong tickets mà code không trong scanned
    nếu choice == 4: in số khách đã vào và thoát
    ngược lại: báo lựa chọn không hợp lệ
```

## 3. Sau từng thao tác

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| Ban đầu | `set()` | 8 | Chưa có khách vào |
| Quét `LT1001` | `{"LT1001"}` | 8 | Mời vào ghế F07 |
| Quét lại `LT1001` | `{"LT1001"}` | 8 | Từ chối, vé đã quét ghế F07 |
| Quét `LT2001` | `{"LT1001"}` | 8 | Vé lạ, không thuộc suất |
| Quét `LT1003` | `{"LT1001", "LT1003"}` | 8 | Mời vào ghế G01 |
| Hoàn `LT1005` | `{"LT1001", "LT1003"}` | 7 | Vé bị xóa khỏi suất; ghế H10 mở lại |
| Hoàn `LT1003` đã quét | `{"LT1001", "LT1003"}` | 7 | Từ chối hoàn |
| Thống kê sau khi hoàn | `{"LT1001", "LT1003"}` | 7 | `Đã vào 2/7 khách` |
| Xem chưa vào | `{"LT1001", "LT1003"}` | 7 | LT1002, LT1004, LT1006, LT1007, LT1008 |
| Quét lại `LT1005` sau hoàn | `{"LT1001", "LT1003"}` | 7 | Vé không thuộc suất |
| Thoát | `{"LT1001", "LT1003"}` | 7 | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

## 4. Dict, set và Big-O

### Vì sao dùng dict cho vé của suất

`tickets` lưu mã vé -> ghế và giữ thứ tự chèn của các vé được bán. Tra cứu vé, lấy ghế và xóa vé hoàn bằng dict có độ phức tạp trung bình `O(1)`. Duyệt dict chỉ cần khi lập danh sách vé chưa vào.

### Vì sao dùng set cho vé đã quét

Set không lưu ghế mà chỉ lưu nhanh mã vé đã quét. Kiểm tra `code in scanned` và thêm `scanned.add(code)` đều trung bình `O(1)`, phù hợp quét vé nhiều lần.

### Big-O

- `scan(tickets, scanned, code)`: trung bình `O(1)` vì tra cứu dict và set không duyệt danh sách vé.
- `refund(tickets, scanned, code)`: trung bình `O(1)` vì kiểm tra set/dict và `pop()` dict.
- `arrived_line(tickets, scanned)`: `O(1)` vì lấy độ dài của hai cấu trúc.
- `not_arrived(tickets, scanned)`: `O(n)` với `n` là số vé còn thuộc suất, do phải duyệt dict một lần để giữ thứ tự bán.
