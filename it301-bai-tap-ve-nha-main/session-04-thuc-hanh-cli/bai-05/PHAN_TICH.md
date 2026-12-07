# Phân Tích & Thiết Kế — ZaloPay Wallet History CLI

## 1. Input / Output, Edge Cases và Luồng chương trình

### Chức năng 1: Xem số dư và khoản chi lớn nhất
- Input: Danh sách giao dịch txs
- Output bình thường:
  - Khi n <= 500: dùng hàm đệ quy theo chỉ số net_rec tính số dư và dùng hàm đệ quy largest_spend tìm khoản chi lớn nhất -> in Số dư: <tiền> (tính bằng đệ quy, <n> giao dịch) và Khoản chi lớn nhất: <mã> <tiền>
  - Khi n > 500: dùng hàm vòng lặp net_loop tính số dư và không chạy hàm đệ quy tìm khoản chi lớn nhất -> in Số dư: <tiền> (tính bằng vòng lặp, <n> giao dịch)
- Edge case: Danh sách 100.000 giao dịch chuyển sang net_loop chạy dưới 2 giây không lỗi; không có khoản chi trả về None; nhiều khoản chi bằng nhau lấy khoản xuất hiện trước

### Chức năng 2: Nạp hoặc chi
- Input: Danh sách txs, loại giao dịch (NAP hoặc CHI) và số tiền (hỗ trợ cả int và chuỗi số str)
- Output bình thường: Sinh mã kế tiếp (ZP007...), thêm cuối danh sách và in Đã ghi <mã>. Số dư: <tiền>.
- Edge case: Chi đúng bằng số dư hợp lệ về 0đ; chi vượt số dư báo ValueError Số dư không đủ; loại giao dịch sai hoặc số tiền <= 0, số thập phân, chữ, Enter trống báo ValueError và giữ nguyên danh sách

### Chức năng 3: Nạp lịch sử dài (giả lập)
- Input: Danh sách txs hiện tại
- Output bình thường: Tạo 20.000 giao dịch bằng make_big_txs(20000) nối vào danh sách
- Edge case: Tổng giao dịch vượt ngưỡng RECURSION_SAFE = 500 nên chức năng 1 chuyển sang vòng lặp an toàn

### Chức năng 4: Đo đệ quy và vòng lặp
- Input: Kích thước sizes=(200, 400, 800) và số lần lặp number=1000
- Output bình thường: Đo bằng timeit thời gian chạy (ms) của net_rec và net_loop, đồng thời kiểm tra recursion_fails(5000) và in bảng kết quả
- Edge case: Hàm recursion_fails(5000) bắt RecursionError an toàn và trả về True

### Chức năng 5 & Điều hướng Menu
- Input: Chuỗi lựa chọn từ người dùng (1 đến 5)
- Output bình thường: Chọn 5 in lời chào tạm biệt và thoát vòng lặp
- Edge case: Nhập ngoài khoảng 1-5 thì báo không hợp lệ và hỏi lại

### Luồng chương trình (Mã giả)
```text
txs <- make_txs()
LẶP VÔ HẠN:
    HIỂN_THỊ_MENU()
    chon <- NHẬP().strip()
    NẾU chon == 1: gọi balance(txs) -> in số dư kèm phương pháp; nếu len(txs) <= 500 tìm và in khoản chi lớn nhất
    NGƯỢC LẠI NẾU chon == 2: nhập loại và số tiền -> gọi add_tx kiểm tra hợp lệ, số dư -> thêm giao dịch (bắt ValueError in lỗi)
    NGƯỢC LẠI NẾU chon == 3: gọi make_big_txs(20000) nối vào txs -> in thông báo đã nạp
    NGƯỢC LẠI NẾU chon == 4: gọi benchmark(number=1000) đo n = 200, 400, 800 và gọi recursion_fails(5000) -> in bảng
    NGƯỢC LẠI NẾU chon == 5: in lời chào tạm biệt -> THOÁT
    NGƯỢC LẠI: in thông báo chọn sai và lặp lại
