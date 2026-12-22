# Phân tích lỗi: bảng Flash Sale

## 1. Chạy tay thêm 89

| j | So sánh | Dịch? | board |
|---|---|---|---|
| 4 | `149 > 89` đúng | Dịch `149` sang ô 5 | `[49,79,99,99,149,149]` |
| 3 | `99 > 89` đúng | Dịch `99` sang ô 4 | `[49,79,99,99,99,149]` |
| 2 | `99 > 89` đúng | Dịch `99` sang ô 3 | `[49,79,99,99,99,149]` |
| 1 | `79 > 89` sai | Dừng; ô trống là 2 | `[49,79,89,99,99,149]` |

Giá mới được đặt ở ô `j + 1 = 2`. Mã legacy dừng sớm tương tự ở ô 1? Vì cờ `j > 0` không cho xét ô 0, nhưng đây nó dừng ở `j=1` do `79 >= 89` sai. Sau đó đặt tại `j+1=2` và trả `j=1`, nên vị trí thậm chí đúng trong trường hợp này vẫn bị lệch với lần hiện 89.

## 2. Thêm 29

Sau khi thêm tạm 29, `j=4`. Vòng dịch lần lượt so `149,99,99,79,49` đều lớn hơn 29 và dịch sang phải. Tiếp theo `j=0`; mã legacy không xét ô 0 vì điều kiện là `j > 0`, nên dừng ở `j=0`, đặt 29 vào ô `j+1=1`.

Kết quả sai là 29 ở vị trí 1 sau 49. Sau sửa, điều kiện `j >= 0` cho phép xét ô 0. Khi `49 > 29`, dịch sang ô 1 rồi `j=-1`, đặt 29 tại ô `j+1=0`.

## 3. Thêm 99 khi đã có hai món 99

Trong bảng `[49,99,99,149]`, sau khi thêm 99, mã legacy dùng `>=` nên dịch cả hai món 99 sang phải. Món mới bị đặt trước các món 99 cũ, tại vị trí `2` theo vị trí do `j` trả về (hoặc vị trí logic bị đẩy).

Theo quy tắc, chỉ dịch món **đắt hơn** bằng `>`. Khi gặp món 99 không lớn hơn giá mới, vòng dừng và đặt món mới tại vị trí sau hai món 99 cũ, tức vị trí `3`. Dòng gây khác biệt là `while j > 0 and board[j] >= price` dùng `>=` thay vì `>`.

## 4. Lỗi vị trí trả về

Dòng `return j` trả ô cuối cùng của vòng dịch thay cho ô trống `j+1`. Do đó mọi vị trí hợp lệ đều lệch trước một đơn vị so với vị trí thực.

Bảng trống: sau `board.append(59)`, `j=len(board)-2=-1`; vòng không chạy, `board[j+1]=board[0]=59`, nhưng `return j` trả `-1`. Sau sửa trả `j+1=0`, đúng vị trí duy nhất.

## 5. Danh sách lỗi và dữ liệu làm lộ

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| Không cho phép xét ô 0 | `while j > 0 ...` | Giá rẻ nhất; dữ liệu nhỏ nhất `[1]` với `price=0` làm ra `[1,0]`/lệch chỗ thay vì `[0,1]` |
| Dịch cả món cùng giá | `board[j] >= price` | Hai món 99; dữ liệu nhỏ nhất `[1,1]` thêm `1` để lộ thứ tự sai |
| Trả về vị trí sai | `return j` | Bất kỳ phép chèn hợp lệ; dữ liệu nhỏ nhất bảng trống, hoặc `[1]` thêm `2` phải trả 1 nhưng legacy trả 0 |
| Bảng trống trả −1 | Hệ quả `j=-1` và `return j` | `[]`, thêm `59` |

Có 3 lỗi độc lập trong mã: biên vòng dịch, điều kiện `>=`, và giá trị trả về. Trả về sai bảng trống là hệ quả trực tiếp của lỗi `return j`, không phải một lỗi thuật toán thứ tư.

## 6. Số phép so sánh khi thêm một món

Gọi bảng đã xếp có `n` phần tử:

- Nhiều nhất: `n` phép so sánh, khi món mới rẻ hơn mọi phần tử (hoặc bằng phần tử nhỏ nhất ở ô 0 tùy quy tắc; với `>` mỗi ô 0 được so một lần). Sau khi so hết bảng, `j=-1`.
- Ít nhất: `1` phép so sánh, khi món mới đắt hơn hoặc bằng phần tử cuối cùng; vòng dừng ngay sau một lần so ở ô `n-1`.
- Thêm vào bảng trống: `0` phép so sánh.

## 7. So với xếp lại cả bảng

Thêm vào cuối rồi chạy Insertion sort cho cả bảng sẽ so các phần tử trong phần đã xếp lẫn phần tử mới; trường hợp thêm rẻ nhất có thể so `n(n-1)/2` hoặc chạy lại toàn dãy tuỳ cách cài.

Cách chèn một lượt chỉ cần nhiều nhất `n` phép so sánh cho rẻ nhất, và thường ít hơn nhiều; phần còn lại của bảng không được duyệt lại. Không xếp lại các phần tử đã xếp là lợi ích chính.

## 8. Bộ dữ liệu thử

| Dữ liệu | board và vị trí mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Bảng trống | `[]`, thêm `59` -> vị trí `0`, `[59]` | `0, [59]` |
| Giá rẻ nhất | `[49,79,99,149]`, thêm `29` -> vị trí `0`, `[29,49,79,99,149]` | `0, [29,49,79,99,149]` |
| Giá đắt nhất | `[49,79,99,149]`, thêm `199` -> vị trí `4`, `[49,79,99,149,199]` | `4, [49,79,99,149,199]` |
| Giá trùng | `[49,99,99,149]`, thêm `99` -> vị trí `3`, `[49,99,99,99,149]` | `3, [49,99,99,99,149]` |
| Giá ở giữa | `[49,79,99,99,149]`, thêm `89` -> vị trí `2`, `[49,79,89,99,99,149]` | `2, [49,79,89,99,99,149]` |
