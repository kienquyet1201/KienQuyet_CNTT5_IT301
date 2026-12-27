# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp sai / bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không có | Các cặp `(tên, giá)` theo giá tăng; cùng giá theo tên không phân biệt hoa thường | Dùng bản sao đã sắp xếp, vì vậy thứ tự danh sách gốc không đổi (bẫy 1, 4). Danh sách rỗng thì không có dòng sản phẩm. |
| 2. Thêm sản phẩm | Tên và giá dạng chuỗi | Thêm cặp mới vào cuối danh sách gốc; in `Đã thêm <tên đã bỏ khoảng trắng>` | Tên rỗng báo `Tên sản phẩm không được để trống`; trùng tên sau khi bỏ khoảng trắng/không phân biệt hoa thường báo `Sản phẩm đã có: <tên nhập đã bỏ khoảng trắng>`; giá ngoài miền, chữ, số thập phân, âm hoặc rỗng báo lỗi giá. Lỗi không thêm hay sửa dữ liệu (bẫy 2). |
| 3. Đổi giá | Tên và giá mới dạng chuỗi | Cập nhật đúng sản phẩm và in tên chuẩn cùng giá cũ, giá mới | Không tìm thấy tên báo `Không có sản phẩm <tên đã bỏ khoảng trắng>`; giá không hợp lệ báo lỗi giá và không cập nhật (bẫy 2). Cùng giá vẫn được xếp theo tên khi xem bảng (bẫy 1). |
| 4. Xem k sản phẩm rẻ nhất | `k` dạng chuỗi | In `k` sản phẩm đầu của bản sao đã sắp xếp | `k` không phải số nguyên hoặc không thuộc `[1, số sản phẩm]` báo `Số sản phẩm phải từ 1 đến <n>`. Danh sách gốc không bị sắp xếp lại. |
| 5. Thoát | Không có | In số sản phẩm đang lưu rồi kết thúc | Không thay đổi danh sách. |

`make_items()` tạo sáu cặp theo đúng thứ tự ngành hàng gửi. Các hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả hoặc ném `ValueError`; việc nhập/xuất được thực hiện riêng trong `main.py`.

## 2. Luồng chương trình

```text
Khởi tạo items bằng make_items
Lặp:
    In menu và đọc lựa chọn
    Nếu 1: merge_sort_items(items), rồi in danh sách kết quả
    Nếu 2: đọc tên/giá, kiểm tra rồi thêm; lỗi thì in "Lỗi: ..."
    Nếu 3: đọc tên/giá mới, tìm và kiểm tra rồi cập nhật; lỗi thì in "Lỗi: ..."
    Nếu 4: đọc k, kiểm tra rồi in k phần tử rẻ nhất; lỗi thì in "Lỗi: ..."
    Nếu 5: in số sản phẩm và kết thúc
    Nếu khác: báo lựa chọn không hợp lệ và lặp lại
```

Lưu đồ vòng lặp:

```mermaid
flowchart TD
    A[Bắt đầu: make_items] --> B[In menu, đọc lựa chọn]
    B --> C{Lựa chọn}
    C -->|1| D[Sắp xếp bản sao và in bảng]
    C -->|2| E[Đọc tên và giá; kiểm tra, thêm]
    C -->|3| F[Đọc tên và giá mới; kiểm tra, cập nhật]
    C -->|4| G[Đọc k; kiểm tra, in k sản phẩm rẻ nhất]
    C -->|5| H[In số sản phẩm]
    C -->|khác| I[In lựa chọn không hợp lệ]
    D --> B
    E --> B
    F --> B
    G --> B
    I --> B
    H --> J[Kết thúc]
```

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

Khóa so sánh là `(giá, tên.casefold())`. `casefold()` chuẩn hóa chữ hoa/thường mạnh hơn `lower()` cho so sánh tên. Thuật toán làm việc trên lát cắt và trả về danh sách mới.

Các bước:

1. **B1 — Cơ sở:** nếu độ dài bằng 0 hoặc 1, trả về một bản sao của danh sách.
2. **B2 — Chia:** tính `giữa = len(items) // 2`.
3. **B3 — Gọi đệ quy:** sắp xếp riêng nửa trái và nửa phải.
4. **B4 — Hai nửa đã xếp:** mỗi lời gọi trả về danh sách tăng dần theo khóa.
5. **B5 — Trộn:** so sánh phần tử đầu chưa dùng ở hai nửa, đưa phần tử nhỏ hơn vào kết quả; nối các phần tử còn lại.

Lưu đồ cho một lời gọi:

```mermaid
flowchart TD
    A[Nhận items] --> B{Độ dài <= 1?}
    B -->|Có| C[Trả về items[:] bản sao]
    B -->|Không| D[Tính giữa = len // 2]
    D --> E[Đệ quy sắp xếp items[:giữa]]
    D --> F[Đệ quy sắp xếp items[giữa:]]
    E --> G[Trộn hai danh sách theo giá rồi tên]
    F --> G
    G --> H[Trả về danh sách mới]
```

Cây chia và thứ tự trộn cho dữ liệu mẫu (`A` đến `F` theo thứ tự gốc):

```text
Ban đầu: [A Sữa 32k, B Gạo 165k, C Nước mắm 39k, D Dầu 52k, E Mì 105k, F Bánh quy 39k]
                                      chia
                  /-------------------------------------\
        [A Sữa, B Gạo, C Nước mắm]             [D Dầu, E Mì, F Bánh]
               /             \                       /           \
             [A]             [B, C]                 [D]           [E, F]
                              / \                                  / \
                            [B] [C]                              [E] [F]

Trộn:
  [B Gạo 165k] + [C Nước mắm 39k] -> [C Nước mắm 39k, B Gạo 165k]
  [A Sữa 32k] + [C, B]             -> [A Sữa 32k, C Nước mắm 39k, B Gạo 165k]
  [E Mì 105k] + [F Bánh quy 39k]   -> [F Bánh quy 39k, E Mì 105k]
  [D Dầu 52k] + [F, E]             -> [F Bánh quy 39k, D Dầu 52k, E Mì 105k]
  Hai nửa cuối cùng                 -> [A Sữa 32k, F Bánh quy 39k,
                                         C Nước mắm 39k, D Dầu 52k,
                                         E Mì 105k, B Gạo 165k]
```

`Bánh quy` đứng trước `Nước mắm 500ml` vì cùng giá nhưng tên đứng trước theo thứ tự chữ cái.

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Trường hợp cơ sở là gì?** Danh sách rỗng hoặc chỉ có một phần tử; trả `items[:]` để luôn là list mới.
2. **Mỗi bước giải bài toán nhỏ hơn như thế nào?** Chia danh sách thành hai lát cắt với độ dài nhỏ hơn danh sách ban đầu, rồi đệ quy sắp xếp từng nửa.
3. **Có chắc tiến tới trường hợp cơ sở không?** Với `n > 1`, hai nửa có độ dài nhỏ hơn `n`; kích thước giảm cho đến khi bằng 1 (hoặc 0), nên đệ quy dừng.

Nếu chỉ đặt cơ sở `len(items) == 1`, lời gọi với danh sách rỗng không được dừng. Nó tiếp tục chia thành hai danh sách rỗng và gọi lại vô hạn cho đến `RecursionError`. Dùng `len(items) <= 1` xử lý cả đầu vào rỗng lẫn một phần tử. Trả `items[:]` cũng đảm bảo kết quả của danh sách một phần tử không phải chính đối tượng ban đầu.

## 5. Big-O và so sánh với Selection sort

Merge sort chia đôi ở mỗi tầng nên có khoảng `log₂(n)` tầng; mỗi tầng trộn tổng cộng `n` phần tử. Thời gian tốt nhất, trung bình và xấu nhất đều là **O(n log n)**. Bản cài đặt cần **O(n)** bộ nhớ phụ cho các lát cắt và danh sách kết quả; ngăn xếp đệ quy dùng **O(log n)**.

Selection sort cần **O(n²)** phép so sánh. Với 50.000 phần tử, số so sánh xấp xỉ `n(n-1)/2`, khoảng 1,25 tỷ; Merge sort chỉ cần cỡ `n log₂(n)`, khoảng 780.000 mức so sánh. Vì vậy Merge sort phù hợp hơn cho đợt khuyến mãi lớn. Việc sắp xếp trên bản sao còn giữ nguyên thứ tự danh sách gốc để đối soát.
