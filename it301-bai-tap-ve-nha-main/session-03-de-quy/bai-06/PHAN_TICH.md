# Phân Tích Lỗi — Hàm Đệ Quy Tìm Giao Dịch Lớn Nhất Tháng (Ví MoMo)

## 1. Vì sao largest([]) gây IndexError và cách sửa trường hợp cơ sở
- Nguyên nhân gây IndexError: hàm hiện tại chỉ có một điều kiện dừng là if len(transactions) == 1: return transactions[0]; khi truyền vào danh sách rỗng [] (len == 0), hàm bỏ qua điều kiện dừng và thực thi dòng if transactions[0] > ..., lúc này truy cập chỉ số 0 trên list rỗng nên phát sinh IndexError
- Cách sửa trường hợp cơ sở: bổ sung kiểm tra danh sách rỗng ngay đầu hàm (if not transactions: return None hoặc if len(transactions) == 0: return None) trước nhánh len(transactions) == 1, nhờ đó list rỗng trả về None đúng quy định và list có một phần tử vẫn trả về transactions[0]

---

## 2. Cây lời gọi với list [1, 2, 3] (tăng dần) và [3, 2, 1] (giảm dần)

### Trường hợp 1: List tăng dần [1, 2, 3]
- Ở mỗi tầng, phần tử đầu luôn nhỏ hơn giá trị lớn nhất của phần còn lại nên điều kiện if transactions[0] > largest(transactions[1:]) luôn sai, buộc hàm gọi lại largest(transactions[1:]) lần thứ hai:
```text
largest([1, 2, 3])
<<<<<<< HEAD
largest([2, 3])                 (lần 1 trong if)
largest([3]) -> 3           (lần 1 trong if)
largest([3]) -> 3           (lần 2 ở return, vì 2 > 3 sai)
largest([2, 3])                 (lần 2 ở return, vì 1 > 3 sai)
largest([3]) -> 3           (lần 1 trong if)
largest([3]) -> 3           (lần 2 ở return, vì 2 > 3 sai)
=======
├── largest([2, 3])                 (lần 1 trong if)
│   ├── largest([3]) -> 3           (lần 1 trong if)
│   └── largest([3]) -> 3           (lần 2 ở return, vì 2 > 3 sai)
└── largest([2, 3])                 (lần 2 ở return, vì 1 > 3 sai)
    ├── largest([3]) -> 3           (lần 1 trong if)
    └── largest([3]) -> 3           (lần 2 ở return, vì 2 > 3 sai)
>>>>>>> 8e82b99 (nop btvn ss5)
```
- Tổng số lời gọi với [1, 2, 3]: 7 lời gọi (1 lần [1, 2, 3], 2 lần [2, 3], 4 lần [3])

### Trường hợp 2: List giảm dần [3, 2, 1]
- Ở mỗi tầng, phần tử đầu luôn lớn hơn giá trị lớn nhất của phần còn lại nên điều kiện if luôn đúng và trả về ngay lập tức mà không chạy dòng return thứ hai:
```text
largest([3, 2, 1])
<<<<<<< HEAD
largest([2, 1])                 (lần 1 trong if -> trả về 2; 3 > 2 đúng nên dừng)
largest([1]) -> 1           (lần 1 trong if -> trả về 1; 2 > 1 đúng nên dừng)
=======
└── largest([2, 1])                 (lần 1 trong if -> trả về 2; 3 > 2 đúng nên dừng)
    └── largest([1]) -> 1           (lần 1 trong if -> trả về 1; 2 > 1 đúng nên dừng)
>>>>>>> 8e82b99 (nop btvn ss5)
```
- Tổng số lời gọi với [3, 2, 1]: 3 lời gọi (1 lần [3, 2, 1], 1 lần [2, 1], 1 lần [1])

---

## 3. Đếm số lời gọi của mã hiện tại với list tăng dần và giải thích

| Độ dài list n | List tăng dần (số lời gọi = 2^n - 1) | List giảm dần (số lời gọi = n) |
| :---: | :---: | :---: |
| 10 | 1023 | 10 |
| 15 | 32767 | 15 |
| 20 | 1048575 | 20 |

- Giải thích vì sao list giảm dần lại nhanh: với list giảm dần, phần tử đầu transactions[0] luôn lớn hơn kết quả lớn nhất của phần đuôi transactions[1:], nên câu lệnh if transactions[0] > largest(transactions[1:]) luôn đúng và thoát hàm ngay tại lệnh return transactions[0], mỗi tầng chỉ gọi đệ quy đúng 1 lần (tổng n lần); ngược lại với list tăng dần, điều kiện if luôn sai nên mỗi tầng gọi đệ quy 2 lần trên cùng phần đuôi, khiến số lời gọi bùng nổ theo cấp số nhân 2^n - 1 (với n = 30 lên tới 1073741823 lời gọi)

---

## 4. Sửa phần ghép gọi đệ quy 1 lần và độ phức tạp thời gian
- Cách sửa phần ghép: lưu kết quả lời gọi đệ quy trên phần còn lại vào một biến trung gian (rest_max = largest(transactions[1:])) rồi so sánh transactions[0] với biến đó, tránh gọi lại hàm đệ quy lần thứ hai
- Số lời gọi sau khi sửa: với list dài n (n >= 1), mỗi tầng giảm kích thước list đi 1 đơn vị và chỉ gọi đệ quy đúng 1 lần nên tổng cộng cần đúng n lời gọi (list rỗng n = 0 cần 1 lời gọi)
- Độ phức tạp thời gian (Big-O): tính riêng số lời gọi đệ quy là O(n); nếu tính cả chi phí tạo lát cắt transactions[1:] sao chép phần tử ở mỗi tầng thì tổng thời gian là O(n^2)

---

## 5. Chi phí lát cắt transactions[1:] và mức độ ảnh hưởng khi n vài trăm
- Độ dài lát cắt ở mỗi tầng: với list ban đầu dài n, lời gọi đầu tạo lát cắt dài n - 1, lời gọi kế tiếp tạo lát cắt dài n - 2, giảm dần tới lát cắt dài 1 ở tầng gần cuối
- Tổng số phần tử được sao chép: (n - 1) + (n - 2) + ... + 1 + 0 = n * (n - 1) / 2 phần tử
- Mức độ ảnh hưởng khi n chỉ vài trăm: với n = 300, tổng số phần tử sao chép là 300 * 299 / 2 = 44850 tham chiếu (tương đương vài trăm KB bộ nhớ tạm được giải phóng ngay sau mỗi tầng), nên chương trình chạy gần như tức thì (dưới 1 mili-giây) và không gây chậm hay tràn bộ nhớ trong thực tế sử dụng hàng tháng

---

## 6. Bốn bộ dữ liệu thử cho hàm largest

| Bộ thử | Đầu vào transactions | Ý nghĩa kiểm thử | Kết quả mong đợi |
| :--- | :--- | :--- | :---: |
| Bộ 1 | [] | Danh sách rỗng (tháng chưa có giao dịch) | None |
| Bộ 2 | [75000] | Danh sách có đúng một phần tử | 75000 |
| Bộ 3 | [10000, 20000, 30000, 40000] | Danh sách tăng dần (tránh bùng nổ lời gọi) | 40000 |
| Bộ 4 | [200000, 500000, 120000, 500000] | Có hai giao dịch bằng nhau và cùng lớn nhất | 500000 |
