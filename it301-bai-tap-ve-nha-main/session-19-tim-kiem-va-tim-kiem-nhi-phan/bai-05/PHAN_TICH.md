# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

Với `routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]`, mã hiện tại có kết quả:

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn sau vòng |
|---:|---:|---:|---:|---|---|---:|
| 1 | 0 | 5 | 2 | Q1-07 | nhỏ hơn TD-11, `lo = mid` thành 2 | 4 |
| 2 | 2 | 5 | 3 | Q3-02 | nhỏ hơn TD-11, `lo = mid` thành 3 | 3 |
| 3 | 3 | 5 | 4 | TD-05 | nhỏ hơn TD-11, `lo = mid` thành 4 | 2 |
| 4 | 4 | 5 | 4 | TD-05 | nhỏ hơn TD-11, `lo = mid` vẫn là 4 | 2 |
| 5 | 4 | 5 | 4 | TD-05 | nhỏ hơn TD-11, `lo = mid` vẫn là 4 | 2 |

## 2. Câu hỏi soát lỗi trả lời "không"

Câu hỏi "đoạn có ngắn đi ít nhất một phần tử sau mỗi vòng chưa tìm thấy không?" được trả lời **không**, bắt đầu từ vòng 4 khi đoạn còn hai phần tử (chỉ số 4–5). Khi đó `mid == lo == 4`; dòng `lo = mid` không tăng `lo` nên cùng đoạn được kiểm tra lại mãi. Dòng đúng phải loại mid đã xét bằng `lo = mid + 1`.

## 3. Lỗi thứ hai (tra AA-00)

Chỉ sửa dòng trên thành `lo = mid + 1`, giữ nguyên lỗi `hi = mid`, rồi tra `AA-00`:

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn sau vòng |
|---:|---:|---:|---:|---|---|---:|
| 1 | 0 | 5 | 2 | Q1-07 | lớn hơn AA-00, `hi = mid` thành 2 | 3 |
| 2 | 0 | 2 | 1 | Q1-01 | lớn hơn AA-00, `hi = mid` thành 1 | 2 |
| 3 | 0 | 1 | 0 | BT-02 | lớn hơn AA-00, `hi = mid` vẫn là 0 | 1 |
| 4 | 0 | 0 | 0 | BT-02 | lớn hơn AA-00, `hi = mid` vẫn là 0 | 1 |
| 5 | 0 | 0 | 0 | BT-02 | lớn hơn AA-00, `hi = mid` vẫn là 0 | 1 |

Hàm **không dừng**. Ở vòng 3 trở đi chỉ còn một phần tử; `mid == hi == 0`, vì thế dòng `hi = mid` không giảm `hi`. Lỗi thứ hai là dòng này phải là `hi = mid - 1`.

## 4. Vì sao Q1-07, BT-02, Q1-01 không bị treo

Ba truy vấn này tìm thấy mã trước khi gặp trạng thái biên làm cho một trong hai đầu mút đứng yên. `Q1-07` nằm ngay tại mid đầu tiên (chỉ số 2). Với `BT-02`, các bước là mid 2, 1, rồi 0 và tìm thấy; với `Q1-01`, các bước là mid 2 rồi 1 và tìm thấy. Các lỗi chỉ làm chương trình lặp vô hạn khi mã không được tìm thấy trong phần còn lại và đoạn chạm biên một hoặc hai phần tử.

## 5. Vì sao hàm sau khi sửa luôn dừng

Khi `routes[mid]` khác `route`, phần tử ở `mid` đã được xét và có thể loại bỏ. Nếu `routes[mid] < route`, cập nhật `lo = mid + 1` loại ít nhất phần tử `mid` cùng nửa trái; nếu `routes[mid] > route`, cập nhật `hi = mid - 1` loại ít nhất `mid` cùng nửa phải. Vì vậy độ dài đoạn `hi - lo + 1` giảm ít nhất 1 sau mỗi vòng chưa tìm thấy. Độ dài là số nguyên không âm khi còn vòng lặp và không thể giảm mãi; cuối cùng `lo > hi`, vòng lặp kết thúc và trả `None`.

## 6. Số vòng nhiều nhất với 500 tuyến

Tối đa **9 vòng**. Mỗi vòng chia phần còn lại xấp xỉ một nửa; `2^8 = 256 < 500`, còn `2^9 = 512`, nên cần nhiều nhất `ceil(log2(500 + 1)) = 9` lần so sánh trong tìm kiếm nhị phân này.

## 7. Độ phức tạp

Thời gian `O(log n)` với `n = len(routes)`, vì mỗi vòng giảm đoạn còn lại xấp xỉ một nửa. Tìm kiếm lặp dùng `O(1)` bộ nhớ phụ.

## 8. Bộ dữ liệu thử

Sáu nhóm dữ liệu kiểm thử (có nhiều truy vấn trong nhóm một tuyến, hai tuyến và mã không có):

| Trường hợp | Dữ liệu và truy vấn | Kết quả mong đợi |
|---|---|---|
| List rỗng | `[]`, tìm `Q1-01` | `None` |
| Một tuyến | `["Q1-01"]`, tìm `AA-00` (nhỏ hơn), rồi `ZZ-99` (lớn hơn) | `None`, `None` |
| Hai tuyến | `["Q1-01", "Q1-07"]`, lần lượt tìm `Q1-01`, `Q1-07` | `0`, `1` |
| Tuyến đầu | `ROUTES`, tìm `BT-02` | `0` |
| Tuyến cuối | `ROUTES`, tìm `TD-11` | `5` |
| Mã không có | `ROUTES`, lần lượt tìm `Q2-04`, `AA-00` | `None`, `None` |

Kết quả chạy thực tế sau khi sửa:

```text
[] / Q1-01 -> None
['Q1-01'] / AA-00 -> None
['Q1-01'] / ZZ-99 -> None
['Q1-01', 'Q1-07'] / Q1-01 -> 0
['Q1-01', 'Q1-07'] / Q1-07 -> 1
ROUTES / BT-02 -> 0
ROUTES / TD-11 -> 5
ROUTES / Q2-04 -> None
ROUTES / AA-00 -> None
```
