# Phân Tích & Thiết Kế — ZaloPay Wallet History CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem số dư và khoản chi lớn nhất
- Input: Danh sách giao dịch txs
- Output bình thường:
  - Khi số giao dịch n <= 500: dùng hàm đệ quy theo chỉ số net_rec tính số dư và dùng hàm đệ quy largest_spend tìm khoản chi lớn nhất -> in Số dư: <tiền> (tính bằng đệ quy, <n> giao dịch) và Khoản chi lớn nhất: <mã> <tiền>
  - Khi số giao dịch n > 500: dùng hàm vòng lặp net_loop tính số dư và không chạy hàm đệ quy tìm khoản chi lớn nhất -> in Số dư: <tiền> (tính bằng vòng lặp, <n> giao dịch)
- Edge case (Bẫy 1, Bẫy 2, Bẫy 3):
  - Danh sách có 100.000 giao dịch: tự động chuyển sang net_loop, hoàn thành dưới 2 giây và không gặp lỗi RecursionError
  - Không có khoản chi nào trong lịch sử (hoặc danh sách rỗng): largest_spend trả về None và không in dòng khoản chi lớn nhất
  - Nhiều khoản chi bằng nhau và cùng lớn nhất: lấy khoản chi xuất hiện trước trong lịch sử

### Chức năng 2: Nạp hoặc chi
- Input: Danh sách txs, loại giao dịch (NAP hoặc CHI) và số tiền nguyên dương
- Output bình thường: Tự sinh mã giao dịch tiếp theo (ZP007, ZP008...), thêm vào cuối danh sách và in Đã ghi <mã>. Số dư: <tiền>.
- Edge case (Bẫy 4):
  - Chi đúng bằng số dư hiện có: hợp lệ và đưa số dư về 0đ
  - Chi vượt quá số dư hiện có: báo ValueError với thông báo Số dư không đủ: còn <số dư> và giữ nguyên danh sách
  - Loại giao dịch không phải NAP/CHI hoặc số tiền <= 0, số thập phân, chữ, Enter trống: báo ValueError đúng thông báo trong docstring của add_tx và giữ nguyên danh sách

### Chức năng 3: Nạp lịch sử dài (giả lập)
- Input: Danh sách txs hiện tại
- Output bình thường: Tạo 20.000 giao dịch giả lập bằng make_big_txs(20000) và nối vào lịch sử hiện tại để kiểm tra cơ chế chuyển sang vòng lặp
- Edge case (Bẫy 1): Sau khi nạp thêm 20.000 giao dịch, tổng số giao dịch vượt ngưỡng RECURSION_SAFE = 500 nên chức năng 1 chạy mượt bằng vòng lặp mà không sập chương trình

### Chức năng 4: Đo đệ quy và vòng lặp
- Input: Không cần nhập thêm tham số từ bàn phím
- Output bình thường: Dùng timeit đo thời gian chạy (tính bằng mili-giây) của net_rec và net_loop với các kích thước n = 200, 400, 800, đồng thời kiểm tra recursion_fails(5000) xem bản đệ quy có gặp RecursionError với 5.000 giao dịch không và in bảng kết quả
- Edge case: Hàm recursion_fails(5000) bắt ngoại lệ RecursionError an toàn và trả về True mà không làm dừng chương trình

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in lời chào tạm biệt và thoát vòng lặp
- Edge case (Bẫy 5): Nhập ngoài khoảng 1-5 (abc, 7, 2.5, Enter trống) thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại

### Luồng chương trình (Mã giả)
```text
txs <- make_txs()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: gọi balance(txs) -> in số dư kèm phương pháp tính; nếu len(txs) <= 500 thì tìm và in khoản chi lớn nhất
    NGƯỢC LẠI NẾU chon == 2: nhập loại (NAP/CHI) và số tiền -> kiểm tra hợp lệ và kiểm tra đủ số dư -> thêm giao dịch (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: gọi make_big_txs(20000) nối vào txs -> in thông báo đã nạp
    NGƯỢC LẠI NẾU chon == 4: gọi benchmark() đo n = 200, 400, 800 và gọi recursion_fails(5000) -> in bảng so sánh
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại