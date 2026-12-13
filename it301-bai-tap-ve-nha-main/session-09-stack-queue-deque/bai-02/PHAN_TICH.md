# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại
- **Giá trị trả về của `matches("{", "]")` trên mã hiện tại:** Hàm trả về `True`. Nguyên nhân là mã hiện tại chỉ kiểm tra `open_ch in "([{" and close_ch in ")]}"`, tức là kiểm tra độc lập xem dấu mở có nằm trong nhóm ngoặc mở và dấu đóng có nằm trong nhóm ngoặc đóng hay không, chứ không đối chiếu đúng từng cặp (`()`, `[]`, `{}`). Do đó `{` và `]` khác loại ngoặc nhưng vẫn trả về `True`.
- **Viết lại `matches`:**
```python
def matches(open_ch, close_ch):
    # True nếu dấu mở open_ch và dấu đóng close_ch là một cặp: (), [] hoặc {}.
    return (open_ch, close_ch) in {("(", ")"), ("[", "]"), ("{", "}")}
```

## 2. Chạy tay mẫu thiếu dấu đóng
Xét mẫu `"Đơn (dự kiến {ngay}"` trên mã `is_balanced` hiện tại (liệt kê các ký tự ngoặc):

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `(` | `["("]` |
| `{` | `["(", "{"]` |

- **Khi hết chuỗi:** Ngăn xếp vẫn còn `["(", "{"]` (hai dấu ngoặc mở chưa được đóng).
- **Giá trị hàm trả về:** Mã hiện tại trả về `True` (sai) vì ở cuối hàm viết cứng `return True` mà quên kiểm tra ngăn xếp có rỗng hay không (`len(stack) == 0`).

## 3. Chạy tay mẫu đóng thừa; cách sửa
- **Chạy tay `"Hoàn tiền) cho đơn {ma_don}"`:** Duyệt qua các ký tự đầu cho tới khi gặp `)`. Nhánh `elif ch in ")]}":` thực thi dòng `top = stack.pop()`. Vì trước `)` chưa có dấu mở nào nên `stack` đang rỗng (`[]`), gọi `stack.pop()` làm chương trình dừng đột ngột và ném ngoại lệ `IndexError: pop from empty list` (khiến mẫu cuối cùng không được kiểm tra).
- **Cách sửa:** Trước khi gọi `stack.pop()` khi gặp dấu đóng, kiểm tra nếu ngăn xếp rỗng (`if not stack:`) thì lập tức `return False`.

## 4. Ba kiểu sai và ba dòng xử lý
Với hàm `is_balanced` đã sửa:

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | `if not matches(top, ch): return False` |
| Đóng thừa | `if not stack: return False` |
| Mở thừa | `return len(stack) == 0` |

## 5. Số lần push, pop; Big-O
Với mẫu tin nhắn dài $n$ ký tự:
- **Số lần `push` tối đa:** $n$ lần (khi tất cả $n$ ký tự đều là dấu ngoặc mở).
- **Số lần `pop` tối đa:** $\lfloor n / 2 \rfloor$ lần (mỗi lần `pop` khớp với một dấu mở đã đẩy vào trước đó; nếu gặp dấu đóng khi ngăn xếp rỗng thì dừng và trả về `False` ngay).
- **Độ phức tạp thời gian (Big-O):** $O(n)$, vì duyệt qua từng ký tự của chuỗi đúng một lần và mỗi thao tác (`append`, `pop`, kiểm tra cặp trong `set`) thực hiện trong $O(1)$.
- **Độ phức tạp bộ nhớ phụ (Big-O):** $O(n)$, vì trong trường hợp xấu nhất (chuỗi toàn dấu mở) ngăn xếp `stack` lưu tối đa $n$ phần tử.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `""` (chuỗi rỗng) | `True` (Hợp lệ) | `True` (Hợp lệ) |
| `"([)]"` | `False` (Sai ngoặc) | `False` (Sai ngoặc) |
| `")("` | `False` (Sai ngoặc) | `False` (Sai ngoặc) |
| `"({[a]})"` (ngoặc lồng sâu 3 tầng) | `True` (Hợp lệ) | `True` (Hợp lệ) |
| `"((({"` (chỉ có dấu mở) | `False` (Sai ngoặc) | `False` (Sai ngoặc) |

- **Ví dụ làm sai cách chỉ đếm số dấu mở và số dấu đóng bằng nhau:** Mẫu `")("` (hoặc `"{]"`) có tổng số dấu mở bằng tổng số dấu đóng (cùng bằng 1), nên nếu chỉ so sánh số lượng sẽ báo hợp lệ, nhưng thực tế mẫu sai thứ tự đóng trước mở hoặc lệch loại ngoặc.
