# Phân tích lỗi: báo giá kỳ lưu trú theo giá từng đêm

## 1. Mảng cộng dồn hiện tại và mảng đúng

Với tuần mẫu `[800, 800, 950, 1200, 1200, 800, 750]`, mảng cũ là:

```text
[800, 1600, 2550, 3750, 4950, 5750, 6500]
```

Mảng đúng là:

```text
[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]
```

Mảng cũ không có phần tử `0`, dài 7 thay vì 8, và phần tử đứng sau bị dịch: phần tử tại
chỉ số k của mảng cũ là tổng k + 1 đêm đầu. Ví dụ `prefix[1]` của mảng cũ bằng 1600 nhưng
phải bằng tổng một đêm đầu là 800.

## 2. stay_total(prefix, 2, 5) đang cộng những đêm nào

Với mảng cũ, `prefix[5] - prefix[2] = 5750 - 2550 = 3200`. Vì tham chiếu cũ đã dịch sang
phải, phép trừ này tương ứng tổng các đêm 3, 4, 5:

```text
1200 + 1200 + 800 = 3200
```

Kết quả 3200 làm lộ hai lỗi: `2` và `5` là chỉ số sai của hai đầu mút phần tử cộng dồn,
còn thay phải cộng đêm 2, 3, 4 là `950 + 1200 + 1200 = 3350`.

## 3. IndexError khi đặt cả tuần; ví dụ đúng do may mắn

Mảng cũ dài 7 nên chỉ có chỉ số hợp lệ `0..6`. Với checkout `7`, `stay_total` truy cập
`prefix[7]` và gặp `IndexError`. Nhận `0`, trả `1` không gặp truy cập ngoài mảng. Với mảng
cũ hai lần truy cập chỉ số `1` và `0` cho kết quả `1600 - 800 = 800`, nên tổng tiền may mắn
đúng vì đêm 0 và đêm 1 đều 800. Tuy nhiên công thức số đêm vẫn cộng thêm 1 nên dòng này
được ghi là 2 đêm.

Nếu đêm 1 có giá 950, mảng cũ không còn phản ánh đúng đoạn; với nightly `[800, 950, ...]`,
`prefix[1] - prefix[0] = 1750 - 800 = 950` trong trường hợp checkin 0 checkout 1. Dòng vẫn
được in với số đêm thừa một:

```text
Nhận 0, trả 1: 2 đêm, 950 nghìn đồng
```

Thực tế, nếu lưu ý vị trí mảng đúng: `prefix[1] - prefix[0] = 800 - 0 = 800` cho đêm đầu.

## 4. Lỗi số đêm

Tất cả dòng dùng công thức `checkout - checkin + 1`, trong khi đoạn đêm thực tế là nửa
chính quy: đêm `checkin` đến trước `checkout`, gồm `checkout - checkin` đêm. Vì vậy mỗi dòng
đều thừa một đêm.

Khách nhận ngày 2, trả ngày 5 ở các đêm số `2, 3, 4`, tức hai đầu mút của phép cắt
`nightly[2:5]`. Tổng là `950 + 1200 + 1200 = 3350`.

## 5. Chạy tay sau khi sửa

Sau khi sửa, mảng đúng là
`[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]`.

`stay_total(prefix, 5, 6)` thực hiện `prefix[6] - prefix[5] = 5750 - 4950 = 800`.
Phần tử được trừ: `5750 - 4950`.

`stay_total(prefix, 0, 7)` thực hiện `prefix[7] - prefix[0] = 6500 - 0 = 6500`.
Phần tử được trừ: `6500 - 0`.

## 6. 10.000 lượt báo giá trên 365 đêm

Nếu cộng lại `nightly[checkin:checkout]` cho mọi lượt, trường hợp xấu nhất cần cộng 365
đêm cho một lượt. Với 10.000 lượt, xấp xỉ `365 * 10.000 = 3.650.000` phép cộng.
Mảng cộng dồn chỉ dựng một lần sau 365 phép cộng, rồi mỗi lượt báo giá chỉ cần một phép trừ.
Do đó 10.000 lượt chỉ cần 10.000 phép trừ sau khi đã dựng mảng.

## 7. Độ phức tạp

- `build_prefix(nightly)`: thời gian `O(n)`, nơi `n = len(nightly)`.
- `stay_total(prefix, checkin, checkout)`: thời gian `O(1)`, chỉ truy cập hai phần tử và
  thực hiện một phép trừ.
- Mảng cộng dồn cần bộ nhớ phụ `O(n)`, dài `n + 1`.

## 8. Bộ dữ liệu thử

| Nhận, trả | Kết quả mong đợi (cộng tay) | Kết quả sau khi sửa |
|---|---|---|
| 0, 1: một đêm đầu tuần | 1 đêm, 800 nghìn đồng | 1 đêm, 800 nghìn đồng |
| 3, 4: một đêm cuối tuần | 1 đêm, 1200 nghìn đồng | 1 đêm, 1200 nghìn đồng |
| 0, 7: cả tuần | 7 đêm, 6500 nghìn đồng | 7 đêm, 6500 nghìn đồng |
| 6, 7: đêm cuối cùng | 1 đêm, 750 nghìn đồng | 1 đêm, 750 nghìn đồng |
| 1, 3: hai đêm khác giá | 2 đêm, 1750 nghìn đồng (`800 + 950`) | 2 đêm, 1750 nghìn đồng |
