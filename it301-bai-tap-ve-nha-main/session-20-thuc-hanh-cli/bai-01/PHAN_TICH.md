# Phân tích và thiết kế: PNJ Stock Lookup CLI

## 1. Input / Output và các trường hợp biên

| Chức năng | Input | Output thông thường | Biên và lỗi |
|---|---|---|---|
| Xem kho | Không có; dùng danh sách hiện tại | Mỗi sản phẩm một dòng `<vị trí>. <mã> \| <tên>`, vị trí từ 0 | Danh sách rỗng thì không có dòng sản phẩm |
| Tra mã | Chuỗi mã; bỏ khoảng trắng ngoài và chuẩn hóa thành chữ hoa | `Tìm thấy <mã> \| <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <mã> (<k> lần xét)` | Mã không hợp lệ in `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`. Không tìm thấy ở giữa/ngoài khoảng thì trả `None` và số lần xét; kho rỗng trả `None, 0`. Mã đầu và cuối đều được xét. |
| Thêm sản phẩm | Mã và tên | Chèn theo thứ tự mã và in `Đã thêm <mã> ở vị trí <i>` | Mã không hợp lệ báo `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`; mã trùng báo `Lỗi: Mã sản phẩm đã có: <mã>`; tên sau khi bỏ khoảng trắng phải dài 1–30 ký tự, nếu không báo `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự`. Không trường hợp lỗi nào làm đổi kho. Kho rỗng chèn ở vị trí 0; mã nhỏ hơn mọi mã vào đầu, lớn hơn mọi mã vào cuối. |
| Thoát | Lựa chọn `4` | `Kho có <n> sản phẩm. Tạm biệt!` | Không phụ thuộc kho có rỗng hay không. |

Mã hợp lệ có dạng `PNJ` theo sau bởi đúng bốn chữ số ASCII; không phân biệt hoa thường. Lựa chọn menu khác `1`–`4` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi tiếp tục.

## 2. Luồng chương trình

1. Tạo kho bằng `make_stock()` (đã xếp tăng dần theo mã).
2. In menu và nhận lựa chọn.
3. Với `1`, in các cặp theo thứ tự hiện tại, đánh số từ 0.
4. Với `2`, chuẩn hóa/kiểm tra mã, tìm bằng tìm kiếm nhị phân; in kết quả và số phần tử giữa đã xét. Dữ liệu sai chỉ in lỗi, rồi quay lại menu.
5. Với `3`, nhận mã và tên; kiểm tra mã, tìm vị trí chèn, từ chối mã trùng, kiểm tra tên, rồi chèn. Chỉ cập nhật kho sau khi mọi kiểm tra thành công.
6. Với `4`, in số sản phẩm và kết thúc; mọi lựa chọn khác báo lỗi và quay lại bước 2.

## 3. Tìm kiếm nhị phân

`find_item(items, code)` tìm trên đoạn đóng `[lo, hi]`:

1. **B1.** Chuẩn hóa mã, đặt `lo = 0`, `hi = len(items) - 1`, `checks = 0`.
2. **B2.** Nếu `lo > hi`, dừng: mã không có.
3. **B3.** Tính `mid = (lo + hi) // 2`, tăng `checks` một lần. Đây là một phép so mã mục tiêu với `items[mid][0]`.
4. **B4.** Nếu bằng nhau, trả `(mid, checks)`.
5. **B5.** Nếu mã giữa nhỏ hơn mã cần tìm, đặt `lo = mid + 1`; nếu lớn hơn, đặt `hi = mid - 1`.
6. **B6.** Quay lại B2.

Lưu đồ dạng chữ:

```text
Bắt đầu
   |
lo=0, hi=n-1, checks=0
   |
lo <= hi? -- không --> Trả (None, checks) --> Kết thúc
   |
  có
   v
mid=(lo+hi)//2; checks++
   |
so sánh items[mid] với mã
   +-- bằng ------> Trả (mid, checks) ----> Kết thúc
   +-- nhỏ hơn ---> lo=mid+1 --+
   +-- lớn hơn ---> hi=mid-1 -+--> quay lại "lo <= hi?"
```

Chạy tay trên kho mẫu (các chỉ số và mã từ 0 đến 6):

| Mã cần tìm | Lượt | `lo` | `hi` | `mid` | Mã tại `mid` | Kết quả |
|---|---:|---:|---:|---:|---|---|
| PNJ1003 | 1 | 0 | 6 | 3 | PNJ1017 | Mã giữa lớn hơn; `hi = 2` |
| PNJ1003 | 2 | 0 | 2 | 1 | PNJ1008 | Mã giữa lớn hơn; `hi = 0` |
| PNJ1003 | 3 | 0 | 0 | 0 | PNJ1003 | Tìm thấy vị trí 0, 3 lần xét |
| PNJ1030 | 1 | 0 | 6 | 3 | PNJ1017 | Mã giữa nhỏ hơn; `lo = 4` |
| PNJ1030 | 2 | 4 | 6 | 5 | PNJ1026 | Mã giữa nhỏ hơn; `lo = 6` |
| PNJ1030 | 3 | 6 | 6 | 6 | PNJ1030 | Tìm thấy vị trí 6, 3 lần xét |
| PNJ1020 | 1 | 0 | 6 | 3 | PNJ1017 | Mã giữa nhỏ hơn; `lo = 4` |
| PNJ1020 | 2 | 4 | 6 | 5 | PNJ1026 | Mã giữa lớn hơn; `hi = 4` |
| PNJ1020 | 3 | 4 | 4 | 4 | PNJ1021 | Mã giữa lớn hơn; `hi = 3` |
| PNJ1020 | — | 4 | 3 | — | — | `lo > hi`, không có; 3 lần xét |

## 4. Điều kiện vòng lặp và tính dừng

Đoạn tìm kiếm là đoạn **đóng** `[lo, hi]`, nên khi `lo == hi` vẫn còn đúng một phần tử cần xét. Điều kiện phải là `lo <= hi`. Nếu dùng `lo < hi`, lúc tìm `PNJ1003` ở kho mẫu, sau hai lượt ta có `lo = hi = 0`; vòng lặp dừng mà chưa so sánh phần tử 0, nên báo sai rằng không có. Cùng lỗi xảy ra với phần tử cuối.

Mỗi lượt không tìm thấy đều thay cận qua `mid`: hoặc `lo` tăng lên `mid + 1`, hoặc `hi` giảm xuống `mid - 1`. Vì vậy độ dài đoạn ứng viên giảm nghiêm ngặt (ít nhất còn một nửa), không thể lặp mãi. Khi đoạn rỗng (`lo > hi`) thuật toán kết thúc. Kho rỗng bắt đầu ngay với `lo = 0`, `hi = -1`, nên có 0 lần xét.

## 5. Số lần xét và Big-O

- Với `n >= 1`, tìm kiếm nhị phân thực hiện nhiều nhất `floor(log2(n)) + 1` lần xét (tương đương `ceil(log2(n + 1))`); với `n = 0` là 0. Khi `n = 9000`, tối đa 14 lần xét.
- Tra cứu: thời gian `O(log n)`, bộ nhớ phụ `O(1)`.
- Tìm vị trí chèn bằng tìm kiếm nhị phân cận trái: `O(log n)`.
- Chèn vào list Python cần dịch chuyển phần tử phía sau vị trí chèn, nên tốn `O(n)` thời gian trong trường hợp xấu nhất; tổng thêm sản phẩm là `O(n)` thời gian và `O(1)` bộ nhớ phụ ngoài phần dữ liệu dịch chuyển của list.
