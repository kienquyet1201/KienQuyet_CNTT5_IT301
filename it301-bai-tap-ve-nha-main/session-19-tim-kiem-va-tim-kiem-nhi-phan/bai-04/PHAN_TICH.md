# Phân tích lỗi: cước giao theo khối lượng

## 1. Bảng tra chín kiện

| Khối lượng (g) | `bisect_right(LIMITS, w)` | `bisect_left(LIMITS, w)` | Cước mã hiện tại (đồng) | Cước đúng (đồng) |
|---:|---:|---:|---:|---:|
| 350 | 0 | 0 | 22000 | 22000 |
| 500 | 1 | 0 | 27000 | 22000 |
| 501 | 1 | 1 | 27000 | 27000 |
| 1000 | 2 | 1 | 33000 | 27000 |
| 2000 | 3 | 2 | 45000 | 33000 |
| 5000 | 4 | 3 | 60000 | 45000 |
| 7200 | 4 | 4 | 60000 | 60000 |
| 0 | 0 | 0 | 22000 | Khối lượng không hợp lệ: 0 |
| -50 | 0 | 0 | 22000 | Khối lượng không hợp lệ: -50 |

## 2. Vì sao kiện 500 g lên mức trên

`LIMITS` là `[500, 1000, 2000, 5000]`. Với `w = 500`, `bisect_right` trả về chỉ số `1` vì vị trí chèn nằm **sau** phần tử bằng 500. Chỉ số 1 trỏ đến `FEES[1]`, tức 27000 đồng, nên kiện bị tính lên bậc trên. Trong khi đó `bisect_left` chèn trước phần tử bằng 500, trả chỉ số 0 và chọn `FEES[0]` (22000 đồng).

## 3. Vì sao kiểm thử trước không lộ lỗi

Với 350 g, 501 g và 7200 g, giá trị không bằng ngưỡng nào trong `LIMITS`; do đó `bisect_left` và `bisect_right` trả cùng chỉ số (lần lượt là 0, 1 và 4), nên kết quả không khác nhau. Bộ kiểm thử chỉ dùng các khối lượng "lẻ", không thử chính xác các ngưỡng 500, 1000, 2000 và 5000 g, nên không phát hiện lỗi chọn hàm. Các khối lượng 0 và âm lại bộc lộ lỗi thiếu kiểm tra hợp lệ, không phải lỗi ranh giới của bisect.

## 4. Chọn bisect_left hay bisect_right

Ở bài này, mỗi giá trị trong `LIMITS` là giới hạn trên **bao gồm cả ngưỡng** của mức cước thấp hơn. Vì vậy, khi cân nặng bằng ngưỡng, chỉ số phải dừng trước ngưỡng đó: dùng `bisect_left`. Quy tắc chọn hàm là dựa vào quyền sở hữu giá trị bằng ngưỡng: nếu thuộc mức phía dưới (ngưỡng là giới hạn trên bao gồm), dùng `bisect_left`; nếu thuộc mức phía trên (ngưỡng là điểm bắt đầu bao gồm), dùng `bisect_right`.

## 5. Chặn khối lượng không dương

Thiếu kiểm tra `if weight <= 0: return f"Khối lượng không hợp lệ: {weight}"`. Đặt kiểm tra ngay đầu `shipping_fee`, trước khi tra `LIMITS`/`FEES`, để không coi cân nặng 0 hoặc âm là một kiện hợp lệ thuộc mức cước đầu tiên.

## 6. Nếu đổi quy tắc

Nếu quy tắc đổi thành "từ 500 g trở lên tính 27000 đồng", thì đúng 500 g thuộc bậc phía trên. Khi đó dùng `bisect_right`; kiện 500 g sẽ tính 27000 đồng.

## 7. Độ phức tạp

Với `k` mức/ngưỡng, tìm chỉ số bằng bisect trên danh sách đã sắp xếp tốn `O(log k)` thời gian và `O(1)` bộ nhớ phụ. Chuỗi `if … elif` kiểm tra tuần tự có độ phức tạp thời gian xấu nhất `O(k)` (và `O(1)` bộ nhớ phụ). Kiểm tra đầu vào không dương là `O(1)`.

## 8. Bộ dữ liệu thử

Bộ dữ liệu: `500, 1000, 2000, 5000, 501, 1001, 2001, 5001, 1, 0, -1` (mỗi ngưỡng, ngưỡng cộng 1 g, 1 g, 0 g và số âm).

| Khối lượng (g) | Kết quả mong đợi |
|---:|---|
| 500 | 22000 |
| 1000 | 27000 |
| 2000 | 33000 |
| 5000 | 45000 |
| 501 | 27000 |
| 1001 | 33000 |
| 2001 | 45000 |
| 5001 | 60000 |
| 1 | 22000 |
| 0 | Khối lượng không hợp lệ: 0 |
| -1 | Khối lượng không hợp lệ: -1 |

Kết quả chạy thực tế sau khi sửa:

```text
500 g -> 22000
1000 g -> 27000
2000 g -> 33000
5000 g -> 45000
501 g -> 27000
1001 g -> 33000
2001 g -> 45000
5001 g -> 60000
1 g -> 22000
0 g -> Khối lượng không hợp lệ: 0
-1 g -> Khối lượng không hợp lệ: -1
```
