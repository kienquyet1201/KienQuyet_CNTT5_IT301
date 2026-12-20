# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)

| Lần hỏi | Khóa (`int(distance_km)`) | Gọi dịch vụ? | `_cache` sau lần hỏi |
|---|---|---|---|
| `quote(5.2, "Bike")` | `5` | Có, lần gọi 1; lưu giá Bike 5.2 km là 35.400 | `{5: 35400}` |
| `quote(5.2, "Car")` | `5` | Không, dùng giá đã lưu của Bike | `{5: 35400}` |
| `quote(5.8, "Bike")` | `5` | Không, dùng lại giá của Bike 5.2 km | `{5: 35400}` |
| `quote(5.24, "Bike")` | `5` | Không, dùng lại cùng giá | `{5: 35400}` |

Chỉ lần hỏi đầu tiên gọi dịch vụ vì cả bốn lần đều quy về cùng khóa nguyên `5`.

## 2. Khóa thiếu loại xe; vì sao không dùng list

Giá phụ thuộc ít nhất vào quãng đường, loại xe và trạng thái giá như `surge`. Khóa cũ chỉ chứa `int(distance_km)`, nên không phân biệt loại xe hay phần thập phân của quãng đường. Cụ thể, yêu cầu Car 5.2 km dùng nhầm giá Bike 5.2 km vì cùng khóa `5`. Thiết kế khóa mới gồm quãng đường đã làm tròn và loại xe; trạng thái surge được xử lý bằng cách xóa cache khi surge thay đổi.

List như `[distance, vehicle]` không dùng làm khóa dict được vì list mutable và không hashable; Python báo `TypeError: unhashable type: 'list'`. Tuple `(distance, vehicle)` với các phần tử hashable dùng được làm khóa.

## 3. `int` hay `round`

| Quãng đường | `int(distance_km)` | `round(distance_km, 1)` |
|---:|---:|---:|
| 5.2 | 5 | 5.2 |
| 5.24 | 5 | 5.2 |
| 5.8 | 5 | 5.8 |
| 5.25 | 5 | 5.2 |

Theo cách `int`, cả bốn khóa đều trùng nhau ở `5`. Theo `round(..., 1)`, 5.2, 5.24 và 5.25 cùng thành 5.2; 5.8 thành khóa khác là 5.8. Python làm tròn tie-to-even tại chữ số cuối: `round(5.25, 1)` là 5.2.

## 4. Gọi dịch vụ với quãng đường nào

Đặc tả yêu cầu đưa quãng đường đã làm tròn vào dịch vụ, để giá ứng với khóa không phụ thuộc yêu cầu nào tình cờ đến trước. Nếu dùng quãng đường gốc, các khoảng cách cùng làm tròn thành 5.2 có thể cho giá khác nhau, và cache sẽ giữ kết quả của lần gọi đầu tiên:

- Hỏi 5.21 km trước: Bike tính `13000 + 4300 * 5.21 = 35403`, làm tròn thành 35.400; hỏi tiếp 5.24 km thì dùng lại 35.400.
- Hỏi 5.24 km trước: Bike tính `35532`, làm tròn thành 35.500; hỏi tiếp 5.21 km thì dùng lại 35.500.

Hai thứ tự cho cùng khóa 5.2 nhưng giá trong cache khác nhau. Sau sửa, cả hai đều gọi dịch vụ với đúng 5.2 km và giá là 35.400.

## 5. `clear` và `clear()`

`self._cache.clear` chỉ truy cập và trả về đối tượng phương thức; không có dấu ngoặc nên phương thức không được gọi. Python không báo lỗi vì truy cập phương thức là thao tác hợp lệ, chỉ là giá trị trả về bị bỏ qua. Gọi `self._cache.clear()` mới thực sự xóa các phần tử.

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

Với cache sau sửa, bốn lần hỏi giá đầu tiên chỉ có 3 khóa khác nhau nên gọi dịch vụ 3 lần. 1.000 lần hỏi tiếp Car 5.2 km đều là hit. Sau `reset()`, hỏi lại Car gọi thêm một lần: tổng cộng 4 lần. Không có cache, bốn yêu cầu đầu + 1.000 lần lặp + lần hỏi sau reset là 1.005 lần gọi. Cache tiết kiệm 1.001 lần gọi trên toàn kịch bản, tương đương `1.001 * 300 ms = 300.300 ms` (300,3 giây); riêng vòng lặp 1.000 lần tiết kiệm 1.000 lần gọi, tức 300 giây.

## 7. Kích thước bộ nhớ đệm

Nếu chỉ nhận các quãng đường từ 0.1 đến 50.0 km theo bước 0.1 km thì có 500 khoảng cách và 2 loại xe, tối đa `500 * 2 = 1.000` khóa. Với đầu vào tùy ý hoặc không giới hạn loại xe, số khóa có thể tăng mãi; `reset()` cũng giải phóng các mục đã cache. Cache không đáng dùng nếu hầu như không có yêu cầu lặp lại, dịch vụ tính giá rất rẻ/nhanh, hoặc chi phí bộ nhớ và invalidation lớn hơn lợi ích.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Cùng 5.2 km cho Bike và Car | Giá lần lượt 35.400 và 90.700; 2 lần gọi, 2 khóa | Đúng |
| Hỏi Bike 5.2 km và 5.24 km | Cùng giá 35.400 do cùng khóa 5.2; chỉ 1 lần gọi | Đúng |
| Hỏi Car 5.2 km, đổi surge thành 1.5, gọi `reset()`, hỏi lại | Cache về 0 sau reset; báo 136.100; tổng 2 lần gọi | Đúng |
| Hỏi Car 5.2 km, đổi surge thành 1.5 nhưng không reset | Trả giá cache cũ 90.700; không gọi dịch vụ thêm. Chủ gọi phải reset khi surge đổi | Đúng theo hành vi cache |
| Hỏi cùng một khóa 1.000 lần | 1 lần gọi dịch vụ, 1 giá được lưu; mọi kết quả như nhau | Đúng |

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
