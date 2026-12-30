# Phân tích lỗi: trung bình trượt lượt tìm kiếm

## 1. Chạy tay mã hiện tại (k = 3)

| i | counts[i] | total sau vòng | Tổng đúng của cửa sổ |
|---|---|---|---|
| 3 | 120 | 285 | 245 |
| 4 | 90 | 375 | 280 |
| 5 | 60 | 435 | 270 |
| 6 | 30 | 465 | 180 |
| 7 | 85 | 550 | 175 |

Cửa sổ đầu tiên trước vòng lặp có `total = 40 + 55 + 70 = 165`, đúng.

## 2. Lỗi làm tổng chỉ tăng

Ở các vòng từ `i = 3` trở đi, mã chỉ cộng `counts[i]` nhưng không trừ phần tử vừa ra
khỏi cửa sổ. Vì vậy tổng chỉ tăng dồn và sai lệch bước với giải thuật cửa sổ trượt.

Tại `i = 3`, cửa sổ cũ là `[40, 55, 70]`, cửa sổ mới là `[55, 70, 120]`. Phải thực hiện
`165 + 120 - 40 = 245`; giờ đáng lẽ bị trừ là giờ `counts[0] = 40`.

## 3. Vì sao k = 8 vẫn đúng

Với `k = 8` bằng đúng số giờ, tổng ban đầu là tổng toàn bộ dãy:
`40 + 55 + 70 + 120 + 90 + 60 + 30 + 85 = 550`. Không có vòng lặp nào chạy sau
tổng ban đầu, nên mã thiếu phép trừ không thể làm sai. Trường hợp này chỉ kiểm tra đúng
cửa sổ duy nhất và không phát hiện lỗi ở các cửa sổ trượt.

## 4. k lớn hơn số giờ

Với `k = 9`, `sum(counts[:9])` vẫn cộng cả 8 phần tử có trong dãy, cho `550`, rồi mã
tạo `[550]`. Nó vì vậy in trung bình `550 / 9 = 61.1`, dù không tồn tại cửa sổ 9 giờ.

Theo đặc tả phải trả `[]`. Đây là kết quả hợp lý vì không có cửa sổ nào thỏa mãn
`n - k + 1 > 0`; `[]` biểu diễn tập cửa sổ rỗng thay vì báo lỗi dữ liệu hợp lệ.

## 5. k = 0

Với mã hiện tại, `sum(counts[:0])` cho `0`, sau đó `moving_average` thực hiện
`total / k`, nên `ZeroDivisionError` phát sinh trong `moving_average`, không phát sinh
trong `window_sums` trước đó. Sau khi sửa, `window_sums` kiểm tra `k <= 0` trước mọi phép
cộng/chia và trực tiếp báo `ValueError("k phải lớn hơn 0")`.

## 6. Chạy tay sau khi sửa (k = 3)

Tổng cửa sổ đúng:

```text
165, 245, 280, 270, 180, 175
```

Trung bình tương ứng:

```text
55.0, 81.666..., 93.333..., 90.0, 60.0, 58.333...
```

Làm tròn một chữ số thập phân là `55.0 81.7 93.3 90.0 60.0 58.3`.
Trung bình cao nhất là `93.3` (làm tròn một chữ số), tại cửa sổ giờ thứ 3-5:
`70, 120, 90`.

## 7. Số phép tính và độ phức tạp

Với 200.000 giờ và `k = 50.000`, tính lại từng cửa sổ bằng `sum(counts[i:i+k])`
cần khoảng `50.000` phép cộng cho mỗi cửa sổ. Có `200.000 - 50.000 + 1 = 150.001`
cửa sổ, nên xấp xỉ `150.001 * 50.000 = 7.500.050.000` phép cộng.
Độ phức tạp là `O(nk)`.

Cửa sổ trượt tính tổng k giờ đầu bằng khoảng `50.000` phép cộng ban đầu, rồi mỗi cửa sổ
kế tiếp cộng giờ mới và trừ giờ ra trong `150.000` bước. Cần xấp xỉ
`50.000 + 150.000 = 200.000` phép cộng, cộng thêm 150.000 phép trừ.
Độ phức tạp là `O(n)`. Kết quả trả về cần bộ nhớ `O(n - k + 1)`; riêng mảng kết quả
là kết quả trả ra chứ không phải mảng cộng dồn trung gian.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| k = 1, dãy mẫu | `[40, 55, 70, 120, 90, 60, 30, 85]`; đường trung bình giống hệt dãy gốc | `[40, 55, 70, 120, 90, 60, 30, 85]` |
| k = n = 8, dãy mẫu | `[550]`; một cửa sổ là cả dãy | `[550]` |
| k = n + 1 = 9, dãy mẫu | `[]`; dòng in `(không đủ dữ liệu)` | `[]`; dòng in `(không đủ dữ liệu)` |
| Dãy rỗng `[]`, k = 1 | `[]`; dòng in `(không đủ dữ liệu)` | `[]`; dòng in `(không đủ dữ liệu)` |
| k = 0, dãy mẫu | Báo `ValueError("k phải lớn hơn 0")` | Báo `ValueError("k phải lớn hơn 0")` |
