# Phân tích lỗi: báo cáo số phép so sánh

## 1. Mỗi dòng dem += 1 đang đếm gì

| Hàm | Vị trí bộ đếm | Thực ra đếm |
|---|---|---|
| Selection sort (legacy) | Sau vòng `j`, ngoài `if` | Đếm đúng một lần cho mỗi vòng ngoài `i`: số lượt chọn phần tử nhỏ nhất, không phải số phép so sánh. Khi `n=5`, báo 4 thay cho 10 so sánh. |
| Bubble sort (legacy) | Trong `if a[j] > a[j + 1]` | Chỉ đếm cặp đổi chỗ, không đếm cặp không đổi chỗ. Với `[12,25,18,31,40]` báo 1 thay cho 7 phép so sánh. |
| Insertion sort (legacy) | Trong `while j >= 0 and a[j] > key`, sau điều kiện | Chỉ đếm mỗi lần vòng dịch thực hiện đổi chỗ/dịch phần tử; không đếm lần so làm vòng dừng. Với list gần xếp báo 1 thay cho 5 phép so sánh. |

## 2. Selection trên list đã xếp

Vòng trong lần lượt chạy `4, 3, 2, 1` lần, tương ứng với `i=0,1,2,3`.

Tổng phép so sánh thực: `4+3+2+1=10`. Mã legacy chạy vòng ngoài 4 lần và đặt `dem += 1` sau mỗi lượt chọn, nên báo `4`; nó đang đếm 4 lần swap/lượt chọn, không phải 10 phép so sánh.

## 3. Bubble trên list gần xếp xong

Xét `[12,25,18,31,40]`:

| Lượt | Cặp được so | Cặp đổi chỗ |
|---|---|---|
| 0 | `(12,25)`; `(25,18)`; `(18,31)`; `(31,40)` | `(25,18)` |
| 1 | `(12,18)`; `(18,25)`; `(25,31)` | Không có |

Sau lượt 1 cờ `swapped=False` nên dừng sớm. Có `4+3=7` phép so sánh thực. Mã legacy chỉ tăng bộ đếm trong `if`, nên báo `1` (chỉ cặp đổi chỗ ở lượt 0).

## 4. Insertion trên list gần xếp xong

Với `[12,25,18,31,40]`:

| Lượt `i` | Các phép so | Lối ra vòng dịch |
|---|---|---|
| 1, key=25 | `12 > 25` sai | Điều kiện `a[j] > key` sai; không dịch |
| 2, key=18 | `25 > 18` đúng, rồi `12 > 18` sai | Điều kiện sai ở `j=0` làm vòng dừng |
| 3, key=31 | `25 > 31` sai | Điều kiện sai; không dịch |
| 4, key=40 | `31 > 40` sai | Điều kiện sai; không dịch |

Tổng là `1+2+1+1=5` phép so sánh. Lần so làm vòng dừng là các phép so sai ở cuối lượt (`12 > 25`, `12 > 18`, `25 > 31`, `31 > 40`) và phải được đếm.

## 5. Vì sao dòng xếp ngược trùng số đúng

Dòng xếp ngược làm Bubble đổi chỗ ở mọi cặp và Insertion dịch ở mọi lần so. Vì vậy hai bộ đếm legacy:

- Bubble chỉ tăng trong nhánh đổi chỗ, nên số đếm vừa đúng bằng số cặp so = 10.
- Insertion chỉ tăng khi dịch trong `while`, và với xếp ngược mọi phép so đều đúng nên số đếm lại bằng số phép so = 10.

Trùng hợp này che giấu lỗi đặt bộ đếm. Không suy ra bộ đếm đúng với mọi dữ liệu.

## 6. Bảng sau khi sửa và thuật toán nên dùng

| Dữ liệu | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| đã xếp | 10 | 4 | 4 |
| gần xếp xong | 10 | 7 | 5 |
| xáo trộn | 10 | 9 | 8 |
| xếp ngược | 10 | 10 | 10 |

- Đã xếp: Bubble (cờ dừng sớm) hoặc Insertion đều tốt, 4 phép so sánh.
- Gần xếp xong: Insertion tốt nhất, 5 phép.
- Xáo trộn: Insertion tốt nhất trong bảng, 8 phép.
- Xếp ngược: ba thuật toán đều 10 phép so sánh cho `n=5`; có thể chọn Selection khi cần thời gian cố định.

## 7. Đếm thêm j >= 0

Nếu đếm cả điều kiện `j >= 0`, đó là một phép kiểm tra bổ sung mỗi khi điều kiện vòng lặp được đánh giá. Đây không còn là số phép so sánh hai phần tử dữ liệu theo đặc tả.

Nhờ đó Insertion có thể đếm hơn số phép so dữ liệu, đặc biệt ở các lần `j` giảm đến `-1`. Với một số xếp ngược nhỏ, tỷ lệ không còn theo đúng công thức `n(n-1)/2`.

Kết luận "gấp đôi `n` thì số đếm gấp 4 lần" về tiệm cận không đổi: cả hai bộ đếm trong trường hợp xếp ngược hoặc đã xếp vẫn giữ bậc `n^2` khi đếm thêm điều kiện; khi tổng hợp công thức tổng quát, hằng số thay đổi nhưng Big-O vẫn là `O(n^2)`. Khi chọn giữa hai thuật toán theo phép so dữ liệu, không cộng `j >= 0` vào kết quả.

## 8. Bộ dữ liệu thử

| Dữ liệu | Selection | Bubble | Insertion |
|---|---|---|---|
| list rỗng `[]` | 0 | 0 | 0 |
| một phần tử `[7]` | 0 | 0 | 0 |
| 100 phần tử đã xếp `list(range(100))` | 4950 | 99 | 99 |
| 100 phần tử xếp ngược `list(range(100, 0, -1))` | 4950 | 4950 | 4950 |
