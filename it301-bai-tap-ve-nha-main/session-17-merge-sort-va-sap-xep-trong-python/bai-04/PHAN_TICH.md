# Phân tích lỗi: hai nút sắp xếp chuyến

## 1. by_price hiện tại: khóa và kết quả

Hàm cũ dùng `key=lambda t: t[2]`, nên khóa chỉ là giá:

| Chuyến | Khóa | Vị trí trong kết quả |
|---|---:|---:|
| FT105 | 290 | 4 |
| FT103 | 250 | 1 |
| FT102 | 310 | 6 |
| FT108 | 290 | 5 |
| FT101 | 250 | 2 |
| FT110 | 275 | 3 |

Kết quả cũ: `FT103, FT101, FT110, FT105, FT108, FT102`. FT103 đứng trước FT101 vì cả hai có khóa giá 250 và FT103 xuất hiện trước trong list đầu vào. `sorted` ổn định giữ nguyên thứ tự tương đối của các phần tử có khóa bằng nhau; tính ổn định không tự xếp theo giờ. Muốn giờ sớm trước phải thêm giờ vào khóa.

## 2. Lỗi làm mất thứ tự mở bán

Dòng `trips.sort(key=lambda t: t[2])` trong `by_price` làm thay đổi list ngay tại chỗ. Hàm trả về chính list đó, đã bị xếp theo giá. Vì `codes(by_price(trips))` nhận kết quả này, `trips` đã bị thay đổi trước lần in cuối; do đó thứ tự mở bán không còn được giữ.

## 3. Nếu viết `return trips.sort(...)`

`list.sort()` xếp list tại chỗ nhưng trả về `None`, nên hàm sẽ trả `None`. Dòng `codes(by_price(trips))` sau đó gọi `codes(None)`. Khi lặp qua `trips` trong `codes`, chương trình báo `TypeError: 'NoneType' object is not iterable`.

## 4. by_rating hiện tại: khóa và kết quả

Khóa cũ là `(điểm, giá)` và `reverse=True` đảo giảm dần cả hai thành phần:

| Chuyến | Khóa cũ `(điểm, giá)` | Vị trí sau khi đảo |
|---|---|---:|
| FT105 | (4.6, 290) | 4 |
| FT103 | (4.6, 250) | 6 |
| FT102 | (4.8, 310) | 2 |
| FT108 | (4.9, 290) | 1 |
| FT101 | (4.8, 250) | 3 |
| FT110 | (4.6, 275) | 5 |

Kết quả cũ: `FT108, FT102, FT101, FT105, FT110, FT103`. Ở nhóm điểm 4.8, FT102 giá 310 đứng trước FT101 giá 250; ở nhóm 4.6, giá giảm dần là FT105, FT110, FT103. Cả hai nhóm đều ngược yêu cầu phụ là giá thấp trước.

## 5. Khóa đúng cho hai hàm

- Giá thấp trước, giờ sớm trước: `key=lambda t: (t[2], t[1])`. Thành phần giá và giờ đều tăng dần.
- Điểm cao trước, giá thấp trước: `key=lambda t: (-t[3], t[2])`. Đổi dấu điểm để xếp điểm giảm dần, còn giá giữ tăng dần. Không dùng `reverse=True` vì nó sẽ đảo cả giá và làm giá cao đứng trước trong nhóm cùng điểm.

Với dữ liệu mẫu, kết quả lần lượt là `FT101, FT103, FT110, FT108, FT105, FT102` và `FT108, FT101, FT102, FT103, FT110, FT105`. Cả hai hàm dùng `sorted`, nên trả list mới và không thay đổi list đầu vào.

## 6. by_rating bằng hai lượt

Có thể xếp tiêu chí phụ trước, rồi tiêu chí chính sau. Lượt thứ hai ổn định nên thứ tự giá đã xếp được giữ trong từng nhóm có cùng điểm:

```python
by_rating_two_pass = sorted(
    sorted(trips, key=lambda t: t[2]),
    key=lambda t: t[3],
    reverse=True,
)
```

Chạy cách hai lượt trên dữ liệu mẫu cho `FT108, FT101, FT102, FT103, FT110, FT105`, giống khóa tuple `(-t[3], t[2])`.

## 7. Độ phức tạp

Với n chuyến, `sorted` có thời gian O(n log n) trong trường hợp xấu nhất; thuật toán Timsort có thể chạy O(n) trên dữ liệu đã có thứ tự hoặc có các đoạn có thứ tự. Bộ nhớ phụ là O(n) trong trường hợp xấu nhất (Timsort dùng vùng nhớ tạm tuyến tính).

## 8. Bộ dữ liệu thử

Kết quả dưới đây đã chạy trực tiếp với hai hàm sau khi sửa. Các tuple được ghi theo dạng `(mã, giờ, giá, điểm)`.

| Trường hợp | Dữ liệu đầu vào | Kết quả mong đợi / thực tế |
|---|---|---|
| List rỗng | `[]` | `by_price: []`; `by_rating: []` |
| Một chuyến | `[("A", "08:00", 100, 4.0)]` | Cả hai: `[("A", "08:00", 100, 4.0)]` |
| Ba chuyến cùng giá, khác giờ | `[("B", "09:00", 100, 4.0), ("C", "05:30", 100, 4.2), ("A", "07:00", 100, 4.5)]` | `by_price`: C, A, B; `by_rating`: A, C, B |
| Ba chuyến cùng điểm, khác giá | `[("B", "08:00", 300, 4.5), ("A", "09:00", 100, 4.5), ("C", "07:00", 200, 4.5)]` | `by_price`: A, C, B; `by_rating`: A, C, B |

Kết quả thực tế cho từng trường hợp trùng khớp với kết quả mong đợi. Ở hai bộ dữ liệu ba chuyến, thứ tự mã được dùng để thể hiện gọn kết quả; các tuple đầu ra cũng được sắp theo đúng khóa đã nêu.
