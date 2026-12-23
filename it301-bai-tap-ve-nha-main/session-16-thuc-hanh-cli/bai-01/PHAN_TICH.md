# Phân tích và thiết kế: Bảng giá Bách Hóa Xanh

## 1. Input / Output

Mỗi mặt hàng có dạng `[tên, giá]`. `make_items()` giữ thứ tự hàng về: Cải ngọt (18.000), Cà chua (25.000), Hành lá (8.000), Khoai tây (32.000), Cà rốt (22.000). Tên được bỏ khoảng trắng hai đầu và so sánh không phân biệt hoa thường; giá phải là số nguyên từ 1.000 đến 500.000 đồng/kg.

| Chức năng | Input | Output khi hợp lệ | Trường hợp sai / bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Chọn `1` | In toàn bộ mặt hàng tăng dần theo giá, cùng giá xếp theo tên. | Dùng bản sao sâu; thứ tự list gốc không thay đổi. |
| 2. Thêm mặt hàng | Chọn `2`, tên, giá dạng chuỗi | Thêm `[tên đã strip, giá nguyên]` vào cuối và in `Đã thêm <tên>`. | Tên trống: `Lỗi: Tên mặt hàng không được để trống`. Trùng tên, không phân biệt hoa thường: `Lỗi: Mặt hàng đã có: <tên>`. Giá không nguyên, dưới 1.000, trên 500.000, âm, chữ hoặc rỗng: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000`. Bảng giữ nguyên nếu lỗi. |
| 3. Đổi giá | Chọn `3`, tên, giá mới dạng chuỗi | Đổi giá mặt hàng tìm thấy; hiển thị tên và giá cũ/mới. | Tên trống, không tìm thấy, hoặc giá không hợp lệ sẽ in lỗi tương ứng. Tên có thể khác kiểu chữ và khoảng trắng. Không sửa nếu lỗi. |
| 4. Xem k món rẻ nhất | Chọn `4`, k dạng chuỗi | Với `1 <= k <= n`, in k món đầu sau khi xếp tăng dần. | k trống, không nguyên, nhỏ hơn 1 hoặc lớn hơn n: `Lỗi: Số mặt hàng phải từ 1 đến <n>`. Danh sách gốc không đổi. |
| 5. Thoát | Chọn `5` | In `Đã thoát. Số mặt hàng: <n>` rồi kết thúc. | Lựa chọn ngoài 1-5 in lỗi menu và tiếp tục vòng lặp. |

`check_price`, `add_item`, `update_price`, `sort_by_price` và `cheapest` chỉ xử lý dữ liệu; không gọi `input()` hoặc `print()`. Các lỗi dữ liệu được ném dưới dạng `ValueError` để giao diện in với tiền tố `Lỗi:`.

## 2. Luồng chương trình

```text
Khởi tạo items = make_items()
Lặp:
    In menu và đọc lựa chọn
    Nếu 1: Selection sort bản sao sâu và in toàn bảng
    Nếu 2: đọc tên/giá; kiểm tra tên, trùng tên, giá; thêm nếu hợp lệ
    Nếu 3: đọc tên/giá; tìm mặt hàng và kiểm tra giá; cập nhật nếu hợp lệ
    Nếu 4: đọc k; kiểm tra 1 <= k <= n; Selection sort k lượt và in k dòng
    Nếu 5: in số mặt hàng và kết thúc
    Nếu lựa chọn không hợp lệ: in lỗi, quay lại menu
```

## 3. Selection sort trên bản chép

Đầu tiên tạo bản sao tách biệt cho từng cặp: `copied_items = [[name, price] for name, price in items]`. Khóa so sánh là `(giá, tên.casefold())`.

```text
Với i từ 0 đến n-2:
    min_index = i
    Với j từ i+1 đến n-1:
        Nếu (giá[j], tên[j].casefold()) nhỏ hơn khóa tại min_index:
            min_index = j
    Đổi chỗ phần tử i và min_index
```

`cheapest` chỉ thực hiện k lượt, sau đó trả k phần tử đầu; không xếp lại phần đuôi không cần thiết.

### Lưu đồ (dạng văn bản)

```text
 [Bắt đầu]
      |
 [Chép từng cặp]
      |
 [i = 0] -- i < n-1? --Không--> [Trả bản sao] --> [Kết thúc]
      | Có
 [min = i; j = i+1]
      |
    j < n? --Không--> [Đổi phần tử i/min; i = i+1] --+
      | Có                                           |
 [So sánh (giá, tên)]                                |
      |                                              |
 [Cập nhật min nếu nhỏ hơn]                          |
 [j = j+1] ------------------------------------------+
```

### Chạy tay trên 5 mặt hàng mẫu

Viết tắt: CN = Cải ngọt (18.000), CC = Cà chua (25.000), HL = Hành lá (8.000), KT = Khoai tây (32.000), CR = Cà rốt (22.000).

| Bước | Nhỏ nhất tìm thấy trong phần chưa xếp | Hoán đổi | List sau lượt |
|---|---|---|---|
| Ban đầu | — | — | `[CN, CC, HL, KT, CR]` |
| B1 (`i=0`) | HL (8.000) | CN ↔ HL | `[HL, CC, CN, KT, CR]` |
| B2 (`i=1`) | CN (18.000) | CC ↔ CN | `[HL, CN, CC, KT, CR]` |
| B3 (`i=2`) | CR (22.000) | CC ↔ CR | `[HL, CN, CR, KT, CC]` |
| B4 (`i=3`) | CC (25.000) | KT ↔ CC | `[HL, CN, CR, CC, KT]` |

Kết quả: Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây.

## 4. Số phép so sánh

Với n mặt hàng, Selection sort đầy đủ luôn so sánh:

```text
(n-1) + (n-2) + ... + 1 = n(n-1)/2
```

Số phép so sánh không phụ thuộc list đã gần xếp xong hay chưa: mỗi lượt vẫn phải tìm phần tử nhỏ nhất trong toàn bộ phần chưa chốt. Độ phức tạp thời gian O(n²), bộ nhớ phụ O(n). Với 2.000 mặt hàng, có 1.999.000 phép so sánh; `kiem_tra.py` đo và yêu cầu thời gian dưới 3 giây.

Với k lượt đầu, số phép so sánh là `k*n - k*(k+1)/2` (k từ 1 đến n).

## 5. Vì sao chép từng cặp

Chỉ chép list ngoài bằng `items[:]` vẫn giữ tham chiếu tới các cặp con ban đầu. Vì vậy nếu đổi `sorted_items[0][1]`, giá trong `items[0][1]` cũng đổi theo. Tạo từng cặp mới bằng `[[name, price] for name, price in items]` giúp việc hoán đổi và cập nhật trên kết quả không ảnh hưởng dữ liệu gốc hay thứ tự nhập hàng.
