# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Chọn `1` | Mỗi món theo dạng `MÃ | Tên | Giáđ` | Không có bẫy |
| 2. Bán món | Mã món, số ly dạng chuỗi | `Đã bán <Tên>. Trong ca: <Tổng ly> ly` | Mã sai: `Lỗi: Không có món <MÃ>`; ly sai: `Lỗi: Số ly phải từ 1 đến 20`; không thay đổi `sales` |
| 3. Thống kê ca | Chọn `3` | Món đã bán theo thứ tự thực đơn, sau đó `Tổng doanh thu: <Tiền>đ` | Ca rỗng chỉ in `Tổng doanh thu: 0đ` |
| 4. Món bán chạy nhất | Chọn `4` | Liệt kê từng món có số ly lớn nhất: `Bán chạy nhất: <Tên> (<Ly> ly)` | Ca rỗng: `Lỗi: Ca này chưa bán món nào` |
| 5. Thoát | Chọn `5` | `Đã chốt ca. Tạm biệt!` rồi kết thúc | Chọn khác `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Mã món | Chuỗi nhập vào | Chuẩn hóa bằng `strip()` và `upper()` | Khoảng trắng và chữ thường được chấp nhận; mã không có trong thực đơn bị báo |
| Số ly | Chuỗi nhập vào | Chuyển thành số nguyên trong khoảng `1..20` | `0`, `21`, số âm, thập phân, chữ và chuỗi rỗng bị báo; không ghi đè hoặc cộng vào `sales` |

## 2. Luồng chương trình

1. Tạo `menu = make_menu()` và `sales = {}` khi bắt đầu ca.
2. In menu chính; đọc lựa chọn.
3. Với lựa chọn `1`, duyệt thực đơn và in từng món.
4. Với lựa chọn `2`:
   - Đọc mã và số ly.
   - Chuẩn hóa mã thành chữ hoa và bỏ khoảng trắng hai đầu.
   - Kiểm tra mã có trong thực đơn.
   - Chuyển số ly bằng `int()` và kiểm tra khoảng `1..20`.
   - Khi hợp lệ, cập nhật `sales[code] = sales.get(code, 0) + quantity`.
   - Khi lỗi, bắt `ValueError` và in `Lỗi: <thông báo>`.
5. Với lựa chọn `3`, gọi `shift_report()` và in từng dòng kết quả.
6. Với lựa chọn `4`, gọi `best_sellers()`; in từng món bằng nhau theo thứ tự thực đơn, hoặc báo lỗi ca rỗng.
7. Với lựa chọn `5`, in lời chốt ca và thoát vòng lặp.
8. Lựa chọn ngoài `1-5` được báo lỗi và quay lại menu chính.

Mã giả:

```text
menu <- make_menu()
sales <- {}
lặp:
    in_menu_chinh()
    lua_chon <- đọc()
    nếu lua_chon == 1: in thực đơn
    nếu lua_chon == 2:
        code <- chuẩn_hóa(đọc_mã())
        qty <- đọc_số_ly()
        nếu mã không tồn tại: báo Không có món
        nếu qty ngoài 1..20: báo Số ly phải từ 1 đến 20
        sales[code] <- sales.get(code, 0) + qty
    nếu lua_chon == 3: in thống kê theo menu
    nếu lua_chon == 4: tìm ly lớn nhất và liệt kê tên theo menu
    nếu lua_chon == 5: chốt ca và thoát
    ngược lại: báo lựa chọn không hợp lệ

## 3. Dict sales sau từng lần bán

| Lần bán | sales sau lần bán |
|---|---|
| Ban đầu | `{}` |
| Bấm `4` trước khi bán | `{}` |
| Bán `td02`, 3 ly | `{"TD02": 3}` |
| Bán `XX99`, 1 ly (thất bại) | `{"TD02": 3}` |
| Bán `CF03`, 25 ly (thất bại) | `{"TD02": 3}` |
| Bán `CF03`, 3 ly | `{"TD02": 3, "CF03": 3}` |
| Bán `TD02`, 1 ly | `{"TD02": 4, "CF03": 3}` |

## 4. So sánh list các lần bán và dict đếm

### Cách cũ: lưu từng lần bán trong list

- Ghi một lần bán: `O(1)` khi append.
- Cuối ca đếm từng món bằng vòng lặp lồng hoặc duyệt menu rồi list lần bán: xấp xỉ `O(M*N)` nếu với `M` món, `N` lần bán kiểm tra toàn bộ list cho từng món.
- Tổng một ca: `O(N + M*N)`; vì làm thêm thống kê, chi phí lớn theo số lần bán.

### Cách mới: đếm ngay bằng dict

- Chuẩn hóa mã và tra cứu thực đơn trong dict: trung bình `O(1)`.
- Cộng tổng ly cho một món trong `sales`: trung bình `O(1)`.
- Một lần bán: `O(1)` trung bình.
- 100.000 lần bán: `O(100.000)` trung bình.
- Thống kê ca: duyệt `M` món trong thực đơn và tra cứu `sales`, nên `O(M)`.
- Tìm món bán chạy nhất: duyệt `M` món và lấy giá trị trong `sales`, nên `O(M)`.
