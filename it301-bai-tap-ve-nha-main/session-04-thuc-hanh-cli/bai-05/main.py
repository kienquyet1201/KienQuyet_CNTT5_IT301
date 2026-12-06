from vi_dien_tu import (
    RECURSION_SAFE,
    add_tx,
    balance,
    benchmark,
    format_vnd,
    largest_spend,
    make_big_txs,
    make_txs,
    recursion_fails,
)


def print_menu():
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def parse_positive_int(raw_value):
    text = raw_value.strip()
    if not text or not text.isdigit():
        raise ValueError("Số tiền phải là số nguyên dương")
    value = int(text)
    if value <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return value


def main():
    txs = make_txs()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            total_balance, method = balance(txs)
            print(
                f"Số dư: {format_vnd(total_balance)} (tính bằng {method}, {len(txs)} giao dịch)"
            )
            if len(txs) <= RECURSION_SAFE:
                max_spend = largest_spend(txs, 0)
                if max_spend is not None:
                    print(
                        f"Khoản chi lớn nhất: {max_spend[0]} {format_vnd(max_spend[2])}"
                    )

        elif choice == "2":
            raw_type = input("Loại (NAP/CHI): ")
            raw_amount = input("Số tiền (đồng): ")
            try:
                amount = parse_positive_int(raw_amount)
                new_tx, new_balance = add_tx(txs, raw_type, amount)
                print(f"Đã ghi {new_tx[0]}. Số dư: {format_vnd(new_balance)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            extra_txs = make_big_txs(20000)
            txs.extend(extra_txs)
            print(f"Đã nạp thêm 20.000 giao dịch. Tổng hiện có: {len(txs)} giao dịch.")

        elif choice == "4":
            print("n | đệ quy (ms) | vòng lặp (ms)")
            for n, rec_ms, loop_ms in benchmark((200, 400, 800)):
                print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")
            failed = recursion_fails(5000)
            status = "gặp RecursionError" if failed else "không lỗi"
            print(f"Đệ quy với 5000 giao dịch: {status}")

        elif choice == "5":
            print("Đã lưu lịch sử ví. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()