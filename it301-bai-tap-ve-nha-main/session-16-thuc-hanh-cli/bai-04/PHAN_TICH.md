# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

Mỗi khách là `[mã vé, nhóm, ghế]`. Mã vé gồm `VJ` và 4 chữ số, nhóm thuộc Hỗ trợ đặc biệt / SkyBoss / Thường, ghế gồm hàng 1-40 và chữ A-F. Nhập khác kiểu chữ được chuẩn hóa khi check-in.

| Chức năng | Input | Trường hợp hợp lệ | Trường hợp sai / bẫy |
|---|---|---|---|
| 1. Xem thứ tự | Chọn `1` | In bản sao theo nhóm ưu tiên, hàng giảm dần, chữ ghế tăng dần. | Danh sách rỗng: `Không còn khách chờ`. Không thay đổi danh sách gốc. |
| 2. Check-in | Chọn `2`, mã vé, nhóm, ghế | Thêm khách đã chuẩn hóa; ví dụ `vj1007`, `thường`, `25d` thành `VJ1007`, `Thường`, `25D`. | Mã không đúng mẫu: `Mã vé phải có dạng VJ và 4 chữ số`. Mã đã có: `Hành khách đã check-in: <mã>`. Nhóm sai: `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`. Ghế sai: `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`. Ghế đã có: `Ghế <ghế> đã có người`. Bất kỳ lỗi nào cũng không thêm khách. |
| 3. Mời k khách | Chọn `3`, nhập k | Với `1 <= k <= n`, trả/in k mã đầu theo thứ tự lên máy bay và xóa đúng các khách đó khỏi danh sách chờ. | k không phải số nguyên, nhỏ hơn 1 hoặc lớn hơn n: `Số khách phải từ 1 đến <n>`. Danh sách không đổi khi lỗi; mời hết thì danh sách rỗng. |
| 4. Thoát | Chọn `4` | In số khách còn chờ rồi kết thúc. | Lựa chọn ngoài 1-4 báo lỗi menu và tiếp tục vòng lặp. |

Các hàm nghiệp vụ không gọi `input()` hay `print()`. Lỗi dữ liệu được báo bằng `ValueError`; `main.py` chịu trách nhiệm in `Lỗi: <thông báo>`.

## 2. Luồng chương trình

```text
Khởi tạo passengers = make_passengers()
Lặp:
    In menu và đọc lựa chọn
    Nếu 1: tạo bản sao, Insertion sort, in thứ tự hoặc báo danh sách trống
    Nếu 2: đọc mã/nhóm/ghế; kiểm tra và chuẩn hóa; thêm nếu hợp lệ
    Nếu 3: đọc k; kiểm tra 1 <= k <= n; lấy k mã theo thứ tự,
           loại các khách được mời khỏi danh sách chờ
    Nếu 4: in số khách còn chờ và kết thúc
    Nếu lựa chọn sai: in lỗi, quay lại menu
```

## 3. Khóa so sánh ba tiêu chí

Thứ tự nhóm là Hỗ trợ đặc biệt (0), SkyBoss (1), Thường (2). Trong cùng nhóm, hàng lớn hơn lên trước; trong cùng hàng, chữ ghế nhỏ hơn lên trước. Dùng khóa tăng dần:

```text
(hạng_nhóm, -số_hàng, chữ_ghế)
```

Dấu âm biến hàng lớn thành khóa nhỏ hơn: hàng 31 có `-31`, vì thế đứng trước hàng 12 có `-12`. Hai tiêu chí còn lại giữ thứ tự tăng dần bình thường. Ví dụ trong nhóm Thường: `(2, -31, "A") < (2, -31, "F") < (2, -12, "C")`.

## 4. Insertion sort trên bản chép

Mỗi khách được chép thành một list con mới để không làm thay đổi danh sách check-in. Giải thuật lấy từng khách từ trái sang phải, dịch các khách có khóa lớn hơn một vị trí sang phải, rồi đặt khách đang xét vào ô trống. Chỉ dịch khi khóa lớn hơn, nên các khách có cùng khóa vẫn giữ thứ tự check-in.

```text
ban_sao = chép từng khách trong passengers
Với i từ 1 đến n-1:
    khach = ban_sao[i]
    j = i - 1
    Trong khi j >= 0 và khóa(ban_sao[j]) > khóa(khach):
        ban_sao[j+1] = ban_sao[j]
        j = j - 1
    ban_sao[j+1] = khach
Trả ban_sao
```

### Lưu đồ (dạng văn bản)

```text
 [Bắt đầu]
      |
 [Chép từng khách]
      |
 [i = 1] -- i < n? --Không--> [Trả bản chép] --> [Kết thúc]
      | Có
 [Lưu khách hiện tại; j = i-1]
      |
 j >= 0 và khóa(j) > khóa(khách)?
      | Có                         | Không
 [Dịch khách j sang j+1]     [Đặt khách tại j+1]
 [j = j-1] ------------------------|
                                   [i = i+1] -- quay về điều kiện i
```

### Chạy tay trên 6 khách mẫu

Ký hiệu khóa: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2; khóa khách là `(nhóm, -hàng, chữ)`.

| Bước | Khách được chèn | Dịch chuyển | List sau lượt |
|---|---|---|---|
| Ban đầu | — | — | `[VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]` |
| B1 (`i=1`) | VJ1002 (SkyBoss, 2A) | Dịch VJ1001 (Thường) | `[VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]` |
| B2 (`i=2`) | VJ1003 (Thường, 31F) | Dịch VJ1001 (Thường, 12C) | `[VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]` |
| B3 (`i=3`) | VJ1004 (Hỗ trợ đặc biệt, 18B) | Dịch VJ1001, VJ1003, VJ1002 | `[VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]` |
| B4 (`i=4`) | VJ1005 (Thường, 31A) | Dịch VJ1001 rồi VJ1003 (31F) | `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]` |
| B5 (`i=5`) | VJ1006 (SkyBoss, 1C) | Dịch VJ1005, VJ1003, VJ1001 | `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]` |

Thứ tự cuối: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001.
