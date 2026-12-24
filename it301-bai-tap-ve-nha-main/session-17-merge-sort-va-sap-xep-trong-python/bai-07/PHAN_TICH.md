# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

Ký hiệu chuyến bằng mã và giá. Cây chia của sáu phần tử (mid = `len(a) // 2`):

```text
[FT101:250, FT108:290, FT102:310, FT103:250, FT110:275, FT105:290]
├── [FT101:250, FT108:290, FT102:310]
│   ├── [FT101:250]
│   └── [FT108:290, FT102:310]
│       ├── [FT108:290]
│       └── [FT102:310]
└── [FT103:250, FT110:275, FT105:290]
    ├── [FT103:250]
    └── [FT110:275, FT105:290]
        ├── [FT110:275]
        └── [FT105:290]
```

Kết quả từng lần trộn trong mã cũ (điều kiện `<`):

1. `[FT108:290]` với `[FT102:310]` → `[FT108:290, FT102:310]`.
2. `[FT101:250]` với `[FT108:290, FT102:310]` → `[FT101:250, FT108:290, FT102:310]`.
3. `[FT110:275]` với `[FT105:290]` → `[FT110:275, FT105:290]`.
4. `[FT103:250]` với `[FT110:275, FT105:290]` → `[FT103:250, FT110:275, FT105:290]`.
5. Trộn hai nửa `[FT101:250, FT108:290, FT102:310]` và `[FT103:250, FT110:275, FT105:290]` → `[FT103:250, FT101:250, FT110:275, FT105:290, FT108:290, FT102:310]`.

## 2. Lần trộn đưa FT103 lên trước

FT103 bị đưa lên trước FT101 ở lần trộn cuối. Khi đầu hai nửa lần lượt là FT101 giá 250 và FT103 giá 250, phép so sánh `250 < 250` là sai. Nhánh `else` vì vậy lấy FT103 từ nửa phải trước FT101.

## 3. Tính ổn định và dấu so sánh

Một phép sắp xếp ổn định giữ nguyên thứ tự tương đối ban đầu của các phần tử có khóa bằng nhau. Để merge sort ổn định, tại mỗi lần trộn, khi hai khóa bằng nhau phải lấy phần tử bên trái trước: đó là phần tử đứng trước trong thứ tự đầu vào của đoạn đang trộn. Vì vậy điều kiện phải là `key(left[i]) <= key(right[j])`, không phải `<`.

Do list đầu vào đã theo giờ, việc giữ thứ tự trong nhóm cùng giá cũng giữ chuyến sớm trước chuyến muộn. Tính ổn định cần được thực hiện ngay trong vòng `while` trộn hai nửa đã sắp xếp.

## 4. Vì sao lỗi không lộ khi giá khác nhau

Nếu mọi chuyến có giá khác nhau thì không có phép so sánh hai khóa bằng nhau. Mỗi lần trộn chọn phần tử có giá nhỏ hơn, nên `<` và `<=` cho cùng quyết định. Thứ tự ổn định chỉ tạo khác biệt khi có các khóa bằng nhau.

## 5. Lát cắt với k âm và cách sửa

Sau khi xếp, `ranked[:-1]` với `k = -1` lấy mọi phần tử trừ phần tử cuối. Trong dữ liệu mẫu, nó trả các mã `FT101, FT103, FT110, FT108, FT105`; do đó màn hình vẫn hiện năm chuyến. Với `k = 0`, `ranked[:0]` trả `[]`.

Để mọi `k <= 0` đều trả `[]`, kiểm tra `k <= 0` ở đầu `cheapest` và trả về trước khi sắp xếp hay cắt lát.

## 6. Dùng sorted thay thế

`sorted(trips, key=lambda t: t[1])` vẫn giữ quy định cùng giá thì chuyến sớm trước, vì `sorted` của Python ổn định và `trips` ban đầu đã theo thứ tự giờ. Tuy nhiên yêu cầu bài là tự dùng `merge_sort_by`, không thay bằng `sorted` hoặc `sort`.

## 7. Độ phức tạp và ý tưởng khi k nhỏ

Merge sort thực hiện O(n log n) phép so sánh trong trường hợp tổng quát. Bộ nhớ phụ là O(n) cho các list tạm trong quá trình trộn, cộng O(log n) độ sâu ngăn xếp đệ quy. `cheapest` sắp xếp toàn bộ n chuyến, sau đó tạo list mã tối đa `min(k, n)` phần tử.

Khi k rất nhỏ so với n, có thể chỉ giữ k chuyến tốt nhất trong một max-heap kích thước k khi duyệt list, thay vì sắp xếp toàn bộ n chuyến; sau đó sắp xếp k chuyến đã chọn để xuất theo thứ tự mong muốn.

## 8. Bộ dữ liệu thử

Kết quả thực tế dưới đây được chạy với `cheapest` sau khi sửa:

| Dữ liệu | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|
| `k = 0`, danh sách mẫu | `[]` | `[]` |
| `k = 10`, danh sách mẫu có 6 chuyến | Mọi mã theo giá tăng, đồng giá giữ giờ: `["FT101", "FT103", "FT110", "FT108", "FT105", "FT102"]` | `["FT101", "FT103", "FT110", "FT108", "FT105", "FT102"]` |
| Danh sách rỗng, `k = 3` | `[]` | `[]` |
| Ba chuyến cùng giá: `[("05:30", 100, "A"), ("07:00", 100, "B"), ("09:00", 100, "C")]`, `k = 3` | `["A", "B", "C"]` | `["A", "B", "C"]` |
