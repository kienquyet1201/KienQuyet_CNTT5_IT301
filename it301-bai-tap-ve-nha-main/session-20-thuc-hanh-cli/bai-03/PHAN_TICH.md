# Phân tích và thiết kế: Nguyễn Kim Price Filter CLI

## 1. Input / Output và trường hợp biên

| Chức năng | Input | Output thông thường | Biên và lỗi |
|---|---|---|---|
| Xem danh mục | Không có; danh mục hiện tại | Mỗi sản phẩm theo thứ tự `(giá, mã)`, số thứ tự từ 1; cuối danh sách in `Có <n> sản phẩm` | Danh mục rỗng in `Có 0 sản phẩm` |
| Lọc theo giá | Chọn kiểu lọc; giá nguyên 0–200.000.000, có thể có dấu chấm phân cách | In các sản phẩm theo thứ tự danh mục và `Có <n> sản phẩm` | Khoảng `[từ, đến]` tính cả hai đầu. Nếu `từ > đến`, báo `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`. Giá không hợp lệ báo `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. Lựa chọn lọc ngoài 1–4 báo `Lỗi: Lựa chọn lọc phải từ 1 đến 4`. Khoảng không có kết quả in `Có 0 sản phẩm`. |
| Gợi ý ngân sách | Một mức ngân sách hợp lệ | In `Vừa túi tiền nhất: <sản phẩm>` và `Rẻ nhất vượt ngân sách: <sản phẩm>` | Ngân sách thấp hơn giá nhỏ nhất: dòng vừa túi tiền là `không có`; ngân sách bằng hoặc cao hơn giá lớn nhất: dòng vượt ngân sách là `không có`; danh mục rỗng: cả hai là `không có`. |
| Thêm sản phẩm | Giá, mã dạng NK và 4 chữ số, tên 1–40 ký tự | Thêm theo `(giá, mã)`; in `Đã thêm <mã> ở vị trí <i>` với vị trí bắt đầu từ 1 | Báo lỗi giá, mã sai (`Mã sản phẩm phải có dạng NK và 4 chữ số`), mã trùng (`Mã sản phẩm đã có: <mã>`) hoặc tên (`Tên sản phẩm phải có từ 1 đến 40 ký tự`); không thêm nếu dữ liệu sai. Cùng giá thì xếp theo mã. |
| Thoát | Chọn `5` | `Danh mục có <n> sản phẩm. Tạm biệt!` | In đúng số sản phẩm hiện có. |

## 2. Luồng chương trình và menu phụ

1. Tạo danh mục đã xếp theo `(giá, mã)` và tập mã đang có.
2. Lặp menu chính: xem danh mục, vào menu lọc, gợi ý ngân sách, thêm sản phẩm hoặc thoát.
3. Menu lọc nhận lựa chọn 1–4. Các lựa chọn 1–3 kiểm tra giá, gọi hàm truy vấn phù hợp, in danh sách và số lượng. Lựa chọn 4 quay về menu chính. Lựa chọn sai báo lỗi và quay về menu chính.
4. Khi thêm, lần lượt kiểm tra giá, mã, trùng mã, tên; tìm cận bằng `bisect_left`, chèn vào danh mục và cập nhật tập mã chỉ khi mọi dữ liệu hợp lệ.
5. Lỗi dữ liệu được in với tiền tố `Lỗi:`; vòng lặp menu tiếp tục.

## 3. Mốc tìm bằng `bisect_left`

Danh mục được xếp theo tuple `(giá, mã, tên)`. Truyền mốc `(giá,)` để tìm vị trí đầu tiên có giá đó hoặc cao hơn:

- Các tuple được so sánh từ phần tử đầu tiên. Khi giá bằng nhau, tuple mốc ngắn hơn (đã hết phần tử) đứng trước mọi tuple sản phẩm cùng giá có thêm mã và tên. Vì thế `bisect_left(catalog, (p,))` nằm trước cả nhóm giá `p`.
- Lọc dưới `p`: dùng `bisect_left(catalog, (p,))`; lấy lát `catalog[:end]`.
- Lọc từ `p` trở lên: dùng cùng mốc; lấy lát `catalog[start:]`.
- Lọc khoảng đóng `[low, high]`: bắt đầu tại `bisect_left(catalog, (low,))`, kết thúc loại trừ tại `bisect_left(catalog, (high + 1,))`; lấy `catalog[start:end]`.
- Gợi ý: `boundary = bisect_left(catalog, (budget + 1,))`. Sản phẩm vừa túi tiền nhất là phần tử `boundary - 1` nếu có; rẻ nhất vượt ngân sách là phần tử `boundary` nếu có. Dùng `budget + 1` vì giá là số nguyên.
- Thêm sản phẩm: `bisect_left(catalog, (price, code))` tìm cận trái theo giá rồi theo mã, để mã mới vào trước mã lớn hơn trong cùng nhóm giá.

Bảng vị trí của mốc trên danh mục mẫu, chỉ số bắt đầu từ 0:

| Mốc tìm | `bisect_left(catalog, (mốc,))` | Lý do |
|---:|---:|---|
| 3.990.000 | 1 | Vị trí đầu của nhóm NK1002, NK1005 |
| 4.000.000 | 3 | Vị trí đầu có giá lớn hơn 4.000.000 |
| 8.990.000 | 4 | Vị trí đầu của nhóm NK1004, NK1008 |
| 9.000.000 | 6 | Vị trí đầu có giá lớn hơn 9.000.000 |

## 4. Vì sao cận phải dùng `giá đến + 1`

Lát cắt Python lấy phần tử từ đầu đến ngay trước chỉ số kết thúc. Để giữ toàn bộ sản phẩm có giá `high`, cần tìm vị trí đầu tiên có giá lớn hơn `high`. Vì giá là số nguyên, đó là cận `high + 1`; `bisect_left(catalog, (high + 1,))` cung cấp chính xác chỉ số kết thúc loại trừ.

`bisect_right(catalog, (high,))` không phải cận sau nhóm giá `high`: mốc `(high,)` ngắn hơn tuple sản phẩm `(high, mã, tên)`, nên đứng trước các sản phẩm cùng giá. `bisect_right` chèn sau các phần tử bằng đúng tuple mốc, nhưng không có sản phẩm nào bằng tuple ngắn này; kết quả vì vậy vẫn là đầu nhóm `high`, loại nhầm sản phẩm bằng giá đến. Cách dùng `high + 1` với `bisect_left` giữ đủ cả hai đầu.

## 5. Big-O

Gọi `n` là số sản phẩm và `k` là số kết quả được trả:

- Mỗi cận `bisect_left` chạy `O(log n)`; lọc có hai cận và tạo lát cắt `O(k)`, tổng `O(log n + k)` (bộ nhớ kết quả `O(k)`).
- Gợi ý ngân sách chạy `O(log n)` thời gian, `O(1)` bộ nhớ phụ.
- Tìm vị trí chèn chạy `O(log n)`, nhưng chèn vào list có thể dịch chuyển `O(n)` phần tử; tổng thêm sản phẩm `O(n)` thời gian, `O(1)` bộ nhớ phụ ngoài danh sách.
