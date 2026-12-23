# Phân tích: Bách Hóa Xanh Price Board CLI

## 1. Dữ liệu và quy tắc

Mỗi mặt hàng có dạng `[tên, giá]`; giá là số nguyên từ 1.000 đến 500.000 đồng/kg. Tên được bỏ khoảng trắng ở hai đầu và so sánh không phân biệt hoa thường. Các mặt hàng có cùng giá được xếp theo tên không phân biệt hoa thường. Thứ tự nhập hàng được lưu nguyên trong danh sách gốc.

Danh sách `make_items()` ban đầu:

```text
[["Hành lá", 8000], ["Cà chua", 25000], ["Khoai tây", 32000],
 ["Cải ngọt", 18000], ["Cà rốt", 22000]]
```

## 2. Input/Output chức năng

| Chức năng | Input | Trường hợp thường | Trường hợp sai / biên |
|---|---|---|---|
| 1. Xem bảng giá | Chọn `1` | In các mặt hàng tăng dần theo giá, rồi theo tên khi bằng giá. | Chỉ xếp bản sao sâu; danh sách nhập hàng không đổi. |
| 2. Thêm mặt hàng | Chọn `2`, tên, giá | Thêm `[tên đã bỏ khoảng trắng, giá]`; in `Đã thêm <tên>`. | Tên rỗng: `Lỗi: Tên mặt hàng không được để trống`. Tên trùng không phân biệt hoa thường: `Lỗi: Mặt hàng đã có: <tên>`. Giá không phải số nguyên hoặc ngoài khoảng: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000`. Không sửa danh sách khi lỗi. |
| 3. Đổi giá | Chọn `3`, tên, giá mới | Tìm tên không phân biệt hoa thường và cập nhật đúng giá; in `Đã đổi giá <tên>`. | Tên rỗng, không có tên, hoặc giá sai sẽ báo lỗi tương ứng; không cập nhật khi lỗi. |
| 4. Xem k món rẻ nhất | Chọn `4`, số nguyên `k` | Với `1 <= k <= n`, in đúng k món đầu của thứ tự giá/tên tăng dần. | `k` không phải số nguyên, nhỏ hơn 1 hoặc lớn hơn n: `Lỗi: Số mặt hàng phải từ 1 đến <n>`. Không sửa danh sách gốc. |
| 5. Thoát | Chọn `5` | In `Đã thoát. Số mặt hàng: <n>` và kết thúc. | Lựa chọn menu khác `1`-`5`: báo lỗi lựa chọn, tiếp tục menu. |

## 3. Luồng chương trình

```text
Khởi tạo items = make_items()
Lặp:
    In tiêu đề và menu; đọc lựa chọn
    Nếu 1: tạo bản sao sâu, Selection sort, in bản sao
    Nếu 2: đọc tên và giá; kiểm tra tên, trùng tên, giá; thêm nếu hợp lệ
    Nếu 3: đọc tên và giá; tìm tên, kiểm tra giá; cập nhật nếu hợp lệ
    Nếu 4: đọc k; kiểm tra 1 <= k <= số mặt hàng; Selection sort k lượt,
           in k phần tử đầu
    Nếu 5: in số mặt hàng và kết thúc
    Nếu lựa chọn không hợp lệ: in lỗi và quay lại menu
```

Các hàm nghiệp vụ trong `bang_gia.py` không gọi `input()` hay `print()`. Lỗi được trả về cho `main.py` để giao diện hiển thị và tiếp tục chạy.

## 4. Selection sort trên bản chép

Khóa so sánh của mỗi phần tử là `(giá, tên.casefold())`. Trước khi sắp xếp, chép cả danh sách ngoài lẫn từng cặp `[tên, giá]`.

```text
ban_sao = [[item[0], item[1]] cho mỗi item]
Với i từ 0 đến n-2:
    min_index = i
    Với j từ i+1 đến n-1:
        Nếu (ban_sao[j].giá, ban_sao[j].tên) <
           (ban_sao[min_index].giá, ban_sao[min_index].tên):
            min_index = j
    Đổi ban_sao[i] và ban_sao[min_index]
Trả ban_sao
```

Lưu đồ dạng văn bản:

```text
 [Bắt đầu]
      |
 [Chép từng cặp]
      |
 [i = 0] -- i < n-1? --Không--> [Trả bản sao] --> [Kết thúc]
      | Có
 [min = i; j = i+1]
      |
    j < n? --Không--> [Đổi vị trí i, min; i = i+1] --+
      | Có                                           |
 [So sánh khóa j với min]                            |
      |                                              |
 [Cập nhật min nếu nhỏ hơn]                          |
 [j = j+1] ------------------------------------------+
```

### Chạy tay trên 5 mặt hàng

Ký hiệu ngắn: Hành lá = HL (8.000), Cải ngọt = CN (18.000), Cà rốt = CR (22.000), Cà chua = CC (25.000), Khoai tây = KT (32.000). Dãy mỗi lượt thể hiện cả phần đã chốt và chưa chốt.

| Bước | Giá trị nhỏ nhất tìm được ở phần chưa chốt | Hoán đổi | Danh sách sau lượt |
|---|---|---|---|
| Ban đầu | — | — | `[CC, KT, CN, CR, HL]` |
| B1 (`i=0`) | HL (8.000) | CC ↔ HL | `[HL, KT, CN, CR, CC]` |
| B2 (`i=1`) | CN (18.000) | KT ↔ CN | `[HL, CN, KT, CR, CC]` |
| B3 (`i=2`) | CR (22.000) | KT ↔ CR | `[HL, CN, CR, KT, CC]` |
| B4 (`i=3`) | CC (25.000) | KT ↔ CC | `[HL, CN, CR, CC, KT]` |

Kết quả: `Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây`.

## 5. Độ phức tạp và tính đúng

Với n mặt hàng, số phép so sánh khóa của Selection sort đầy đủ luôn là:

```text
(n-1) + (n-2) + ... + 1 = n(n-1)/2
```

Số phép so sánh không phụ thuộc dữ liệu đã gần xếp xong hay chưa, bởi mỗi lượt vẫn phải tìm phần tử nhỏ nhất trong toàn bộ phần chưa chốt. Thời gian là O(n²), bộ nhớ phụ O(n) cho bản sao. Với 2.000 mặt hàng, có 1.999.000 phép so sánh; chương trình kiểm tra giới hạn thực thi dưới 3 giây.

Xem k món rẻ nhất chỉ cần k lượt Selection sort, tương ứng `k*n - k*(k+1)/2` phép so sánh (với `1 <= k <= n`), không cần xếp phần đuôi.

## 6. Vì sao cần chép từng cặp

Chỉ dùng `items[:]` sẽ tạo list ngoài mới nhưng mỗi phần tử con `[tên, giá]` vẫn là cùng một đối tượng với list gốc. Nếu sau đó đổi giá ở bản đã xếp, ví dụ `sorted_items[0][1] = 10000`, giá trong `items[0][1]` cũng bị đổi. Chép từng cặp bằng `[[item[0], item[1]] for item in items]` tách các phần tử con, do đó vừa có thể hoán đổi khi xếp vừa bảo toàn dữ liệu và thứ tự nhập hàng ban đầu.
