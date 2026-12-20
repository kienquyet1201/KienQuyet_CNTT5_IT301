# Phân tích lỗi: bảng tài xế tự mở rộng

## 1. Chạy tay kịch bản (mã hiện tại)

`load_factor()` dùng `//`, nên các giá trị dưới 1 đều bị làm tròn xuống 0. Từ tài xế thứ 1 đến thứ 7, điều kiện `>= 0.75` vẫn sai. Ở tài xế thứ 8, `8 // 8 == 1`, nên resize lần đầu.

| Tài xế thứ | `_size` sau lệnh | `_capacity` sau lệnh | `load_factor()` sau lệnh | Gọi `_resize`? |
|---:|---:|---:|---:|---|
| 1 | 1 | 8 | 0 | Không |
| 2 | 2 | 8 | 0 | Không |
| 3 | 3 | 8 | 0 | Không |
| 4 | 4 | 8 | 0 | Không |
| 5 | 5 | 8 | 0 | Không |
| 6 | 6 | 8 | 0 | Không |
| 7 | 7 | 8 | 0 | Không |
| 8 | 24 | 32 | 0 | Có; resize lồng nhau |
| 9 | 25 | 32 | 0 | Không |
| 10 | 26 | 32 | 0 | Không |
| 11 | 27 | 32 | 0 | Không |
| 12 | 28 | 32 | 0 | Không |
| 13 | 29 | 32 | 0 | Không |

Hệ số tải chỉ có thể là 0 hoặc 1 với số cặp không vượt quá gấp đôi sức chứa: phép chia nguyên luôn bỏ phần lẻ, ví dụ `7 // 8 == 0`, `15 // 8 == 1`. Với `>= 0.75`, do kết quả là số nguyên, điều kiện thực tế chỉ đúng khi `_size >= _capacity`; mã cũ mở rộng lần đầu ở tài xế thứ 8.

## 2. `put` bên trong `_resize`

Lệnh `self.put(pair[0], pair[1])` không nhận ra đây là di chuyển khóa: mỗi cặp được thêm lại vào bucket mới, làm `_size` tăng thêm 1. Ở lần resize đầu, `_size` đã là 8. Khi đưa cặp thứ 8 vào bảng 16 ô, `_size` thành 16 và `16 // 16 == 1`, nên `put` gọi resize lồng nhau.

Chuỗi gọi và số đếm:

```text
put(TX1008), _size 8
└─ _resize 8 -> 16
   └─ put lại cặp thứ 8, _size 16
      └─ _resize 16 -> 32
         └─ put lại 8 cặp, _size 16 -> 24
   └─ quay lại resize ngoài; 8 cặp đã có, không tăng size thêm
Kết thúc lệnh put ngoài: _size 24, _capacity 32
```

Resize ngoài và resize lồng nhau đều kết thúc trong lệnh thêm tài xế thứ 8. Do resize trong không đổi các khóa đã được thêm vào bảng mới, các lệnh tiếp theo không làm tăng size thêm ngoài một lần mỗi mã mới.

## 3. Chỉ sửa `//` thành `/`

Chạy lại với phép chia thực nhưng giữ nguyên điều kiện `>=` và `_resize` gọi `put` cho kết quả:

```text
Sau  6 tài xế: 32 ô, size 18, hệ số tải 0.5625
Sau  7 tài xế: 32 ô, size 19, hệ số tải 0.59375
Sau 13 tài xế: 64 ô, size 37, hệ số tải 0.578125
Tra đúng: 13/13
```

Hệ số tải lúc 6 cặp đúng bằng 0.75, nên `>=` mở rộng ngay ở tài xế thứ 6 (đặc tả yêu cầu chỉ mở rộng khi lớn hơn 0.75). Nghiêm trọng hơn, mỗi lần resize vẫn gọi `put`, làm `_size` tăng thêm khi rehash và có thể gây resize lồng nhau. Vì vậy tên tra cứu đúng nhưng thống kê size, số ô và hệ số tải đều sai.

## 4. `> 0.75` hay `>= 0.75`

Với bảng 8 ô, `>= 0.75` mở rộng ở tài xế thứ 6 (6/8 = 0.75); `> 0.75` mở rộng ở tài xế thứ 7 (7/8 = 0.875), đúng đặc tả. Với bảng 16 ô, các mốc tương ứng là tài xế thứ 12 và thứ 13.

Đã mô phỏng 1.000 khóa với cách rehash không đổi size: cả hai điều kiện đều kết thúc ở 2.048 ô, tức 8 lần tăng gấp đôi. Mốc mở rộng của `>=` là 6, 12, 24, 48, 96, 192, 384, 768; mốc của `>` là 7, 13, 25, 49, 97, 193, 385, 769. Cùng số ô cuối không có nghĩa là cùng thời điểm mở rộng.

## 5. 100 tài xế sau khi sửa

Bảng mở rộng 5 lần, khi thêm tài xế thứ 7, 13, 25, 49 và 97. Kích thước lần lượt tăng 8 -> 16 -> 32 -> 64 -> 128 -> 256. Mỗi lần băm lại số cặp đang có, tổng cộng `7 + 13 + 25 + 49 + 97 = 191` cặp được băm lại. Sau 100 tài xế, `_size` là 100, `_capacity` là 256 và hệ số tải là `100 / 256 = 0.390625`.

## 6. Gấp đôi hay cộng thêm 8 ô

Gấp đôi làm số lần mở rộng tăng theo logarit; tổng số cặp phải băm lại qua các lần mở rộng vẫn tuyến tính theo số tài xế. Nếu mỗi lần chỉ cộng 8 ô, với ngưỡng `> 0.75` và 1.000 tài xế sẽ có 166 lần mở rộng, kết thúc ở 1.336 ô. So sánh: gấp đôi cần 8 lần mở rộng và kết thúc ở 2.048 ô. Cộng cố định tiết kiệm một phần ô dư nhưng phải cấp phát và băm lại lặp lại nhiều lần hơn khi dữ liệu tăng.

## 7. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Thêm 6 mã khác nhau | 8 ô, size 6, hệ số tải 0.75; chưa resize | Đúng |
| Thêm 7 mã khác nhau | 16 ô, size 7, hệ số tải 0.4375; tra đủ 7 mã | Đúng |
| Thêm 1 tài xế rồi cập nhật tên 20 lần | size vẫn 1, capacity vẫn 8, tên cuối cùng được trả về | Đúng |
| Thêm 100 mã khác nhau | 256 ô, size 100; mọi cặp nằm đúng bucket theo `_index`; 5 lần resize | Đúng |
| Tra mã chưa có trong bảng | Trả về `None` (hoặc `default` được truyền vào); size và capacity không đổi | Đúng |

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
