# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp sai / bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí `"1"`, `"2"` hoặc `"3"` | Một bản sao lịch được xếp theo khóa tuple tương ứng | Giá trị khác ba tiêu chí báo `Tiêu chí phải là 1, 2 hoặc 3`. Lịch gốc giữ thứ tự lên lịch. Tiêu chí 2 xử lý đúng giờ/phòng tăng dần khi số ghế bằng nhau. |
| 2. Đặt vé | Mã suất và số vé dạng chuỗi | Giảm ghế trống và in `Đã đặt vé suất <mã>, còn <n> ghế` | Mã không tồn tại báo `Không có suất <mã>`; suất 0 ghế báo `Suất <mã> đã hết vé`; số vé không phải số nguyên dương hoặc vượt ghế trống báo `Số vé phải từ 1 đến <ghế trống>`. Dữ liệu không bị đổi khi lỗi. |
| 3. Xem suất còn vé | Không có | Các suất có ghế trống, xếp theo giờ tăng và phòng tăng | Suất về 0 ghế bị lọc khỏi danh sách kết quả; lịch gốc vẫn giữ thứ tự và số ghế thực tế. |
| 4. Thoát | Không có | In lời chào và kết thúc | Không thay đổi lịch. |

Dữ liệu mỗi suất là `[mã, phim, giờ, phòng, ghế trống]`. Việc tìm mã không phân biệt hoa thường; mã nhập được bỏ khoảng trắng hai đầu. Các hàm nghiệp vụ không đọc hay in dữ liệu.

## 2. Luồng chương trình

```text
Khởi tạo shows bằng make_shows
Lặp:
    In menu chính và đọc lựa chọn
    Nếu 1: in menu tiêu chí, đọc tiêu chí, kiểm tra và in lịch đã xếp
    Nếu 2: đọc mã suất và số vé, tìm suất, kiểm tra ghế, cập nhật ghế, in kết quả
    Nếu 3: lọc suất có ghế > 0, xếp theo tiêu chí 1, in kết quả
    Nếu 4: in lời chào và kết thúc
    Nếu khác: báo lựa chọn không hợp lệ và lặp lại
Mỗi thao tác sai dữ liệu: in "Lỗi: <thông báo>" rồi quay lại menu chính
```

```mermaid
flowchart TD
    A[Bắt đầu: make_shows] --> B[In menu, đọc lựa chọn]
    B --> C{Lựa chọn}
    C -->|1| D[Đọc tiêu chí]
    D --> E{1, 2 hay 3?}
    E -->|Có| F[sorted theo khóa tuple và in]
    E -->|Không| G[In lỗi tiêu chí]
    C -->|2| H[Đọc mã và số vé]
    H --> I[Tìm suất, kiểm tra ghế và cập nhật]
    I --> J[In kết quả hoặc lỗi]
    C -->|3| K[Lọc ghế > 0, xếp theo giờ và in]
    C -->|4| L[In lời chào]
    C -->|Khác| M[In lựa chọn không hợp lệ]
    F --> B
    G --> B
    J --> B
    K --> B
    M --> B
    L --> N[Kết thúc]
```

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

`sorted` so sánh tuple từ trái sang phải: phần tử đầu tiên khác nhau quyết định thứ tự; chỉ khi các phần tử trước bằng nhau Python mới xét phần tử kế tiếp. Các khóa:

| Tiêu chí | Khóa tuple | Ý nghĩa |
|---|---|---|
| 1. Giờ | `(giờ, phòng)` | Giờ tăng dần, rồi phòng tăng dần |
| 2. Ghế trống | `(-ghế_trống, giờ, phòng)` | Ghế giảm dần nhờ đổi dấu; giờ và phòng vẫn tăng dần |
| 3. Phim | `(phim, giờ)` | Tên phim tăng A-Z, rồi giờ tăng |

Chạy tay tiêu chí 2, khóa đầu tiên là số ghế âm:

| Mã | Ghế | Giờ | Phòng | Khóa `(−ghế, giờ, phòng)` |
|---|---:|---|---:|---|
| S01 | 42 | 19:30 | 3 | `(-42, "19:30", 3)` |
| S02 | 120 | 09:15 | 1 | `(-120, "09:15", 1)` |
| S03 | 42 | 09:15 | 2 | `(-42, "09:15", 2)` |
| S04 | 0 | 21:50 | 1 | `(0, "21:50", 1)` |
| S05 | 80 | 14:00 | 2 | `(-80, "14:00", 2)` |
| S06 | 42 | 19:30 | 1 | `(-42, "19:30", 1)` |

Thứ tự khóa tăng dần: **S02, S05, S03, S06, S01, S04**. Ba suất 42 ghế được so tiếp theo giờ tăng; hai suất 19:30 được so tiếp theo phòng tăng nên S06 (P1) trước S01 (P3).

## 4. Vì sao reverse=True sai

Nếu dùng khóa `(ghế_trống, giờ, phòng)` cùng `reverse=True`, Python đảo thứ tự của **mọi thành phần**. Kết quả trên dữ liệu mẫu sẽ là **S02, S05, S01, S06, S03, S04**. Trong nhóm 42 ghế, S01 và S06 (19:30) bị đặt trước S03 (09:15), và giữa hai suất 19:30 phòng 3 lại đứng trước phòng 1. Cả hai tiêu chí phụ đều bị đảo.

Đổi dấu riêng số ghế tạo khóa `(-ghế_trống, giờ, phòng)`: ghế giảm dần nhưng giờ và phòng vẫn tăng dần, không cần `reverse=True`.

## 5. Big-O, sorted và list.sort()

Mỗi lần gọi `sort_shows` tạo một khóa cho mỗi suất rồi sắp xếp bằng Timsort của Python: thời gian trung bình/xấu nhất **O(n log n)**, bộ nhớ phụ **O(n)** cho danh sách kết quả và các cấu trúc tạm. Cách này xếp 20.000 suất hiệu quả hơn thuật toán bậc hai.

`sorted(iterable, key=...)` trả về một list mới, không thay đổi iterable đầu vào; do đó thứ tự lên lịch được bảo toàn. Ngược lại, `list.sort()` sửa list tại chỗ và trả về `None` (không trả list đã sắp xếp), nên gán `shows = shows.sort(...)` sẽ làm `shows` thành `None`.
