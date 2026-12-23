"""Bo kiem tra tu chay cho module va chuong trinh CLI."""

import subprocess
import sys
import time
from pathlib import Path

from bang_gia import (
    PRICE_ERROR,
    add_item,
    change_price,
    cheapest_k,
    make_items,
    selection_sort,
)


def _check(condition, message):
    if not condition:
        raise AssertionError(message)


def test_du_lieu_mau_va_selection_sort():
    items = make_items()
    original = [[item[0], item[1]] for item in items]
    _check(
        items
        == [
            ["Hành lá", 8000],
            ["Cà chua", 25000],
            ["Khoai tây", 32000],
            ["Cải ngọt", 18000],
            ["Cà rốt", 22000],
        ],
        "Sai danh sach hang mau",
    )
    _check(
        selection_sort(items)
        == [
            ["Hành lá", 8000],
            ["Cải ngọt", 18000],
            ["Cà rốt", 22000],
            ["Cà chua", 25000],
            ["Khoai tây", 32000],
        ],
        "Bang gia sap xep sai",
    )
    _check(items == original, "Selection sort da thay doi thu tu goc")

    tied_items = [["Ổi", 20000], ["bưởi", 20000], ["Táo", 20000]]
    expected = [["bưởi", 20000], ["Táo", 20000], ["Ổi", 20000]]
    for _ in range(3):
        _check(selection_sort(tied_items) == expected, "Sap xep cung gia khong on dinh")
    sorted_copy = selection_sort(tied_items)
    sorted_copy[0][1] = 1000
    _check(tied_items[1][1] == 20000, "Ban sao van chia se cap con")


def test_them_va_doi_gia_hop_le_va_sai():
    items = make_items()
    _check(add_item(items, "  Bí đỏ  ", 15000) is None, "Khong them duoc mat hang")
    _check(items[-1] == ["Bí đỏ", 15000], "Ten them moi chua duoc chuan hoa")
    _check(
        add_item(items, "hÀnH LÁ", 9000) == "Mặt hàng đã có: hÀnH LÁ",
        "Khong phat hien ten trung khong phan biet hoa thuong",
    )
    _check(add_item(items, "  ", 15000) == "Tên mặt hàng không được để trống", "Ten rong")
    _check(add_item(items, "Mướp", 800) == PRICE_ERROR, "Chap nhan gia qua thap")
    _check(add_item(items, "Mướp", 500001) == PRICE_ERROR, "Chap nhan gia qua cao")
    _check(add_item(items, "Mướp", 12.5) == PRICE_ERROR, "Chap nhan gia thap phan")
    _check(add_item(items, "Mướp", "abc") == PRICE_ERROR, "Chap nhan gia dang chu")
    _check(add_item(items, "Mướp", True) == PRICE_ERROR, "Chap nhan boolean lam gia")
    _check(items[-1] == ["Bí đỏ", 15000], "Gia sai da lam thay doi bang")

    _check(change_price(items, " cà CHUA ", 30000) is None, "Khong doi duoc gia")
    _check(items[1] == ["Cà chua", 30000], "Doi gia sai mat hang")
    before_invalid_change = [[item[0], item[1]] for item in items]
    _check(change_price(items, "CÀ CHUA", -1) == PRICE_ERROR, "Chap nhan gia am")
    _check(
        change_price(items, "Không có", 20000) == "Không có mặt hàng Không có",
        "Sai thong bao mat hang khong ton tai",
    )
    _check(
        change_price(items, " ", 20000) == "Tên mặt hàng không được để trống",
        "Sai thong bao ten rong khi doi gia",
    )
    _check(items == before_invalid_change, "Thao tac loi da lam thay doi bang")


def test_dai_re_nhat_va_quy_mo():
    items = make_items()
    original = [[item[0], item[1]] for item in items]
    _check(
        cheapest_k(items, 3)
        == [
            ["Hành lá", 8000],
            ["Cải ngọt", 18000],
            ["Cà rốt", 22000],
        ],
        "Dai re nhat sai",
    )
    _check(cheapest_k(items, 1) == [["Hành lá", 8000]], "k=1 sai")
    _check(cheapest_k(items, 5) is not None, "k bang so mat hang khong hop le")
    _check(cheapest_k(items, 0) is None, "Chap nhan k=0")
    _check(cheapest_k(items, 6) is None, "Chap nhan k vuot so mat hang")
    _check(items == original, "Xem dai re nhat da sua list goc")

    large_items = [[f"Rau {index:04d}", 500000 - index] for index in range(2000)]
    started = time.perf_counter()
    large_sorted = selection_sort(large_items)
    elapsed = time.perf_counter() - started
    _check(large_sorted[0][1] == 498001, "Sap xep 2000 mat hang sai")
    _check(elapsed < 3, f"Selection sort 2000 mat hang mat {elapsed:.2f} giay")
    _check(large_items[0][1] == 500000, "Sap xep lon da sua list goc")


def test_chay_cli_voi_du_lieu_sai():
    script = Path(__file__).with_name("main.py")
    inputs = "\n".join(
        [
            "1",
            "2", "  Bí đỏ  ", "15000",
            "2", "hành lá", "9000",
            "2", "Mướp", "800",
            "2", " ", "15000",
            "3", "cà CHUA", "30000",
            "3", "Không có", "20000",
            "4", "0",
            "4", "6",
            "x",
            "5",
            "",
        ]
    )
    completed = subprocess.run(
        [sys.executable, str(script)],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )
    _check(completed.returncode == 0, "CLI ket thuc loi: " + completed.stderr)
    output = completed.stdout
    expected_messages = [
        "Hành lá - 8000 đ/kg",
        "Đã thêm Bí đỏ",
        "Lỗi: Mặt hàng đã có: hành lá",
        "Lỗi: Giá phải là số nguyên từ 1000 đến 500000",
        "Lỗi: Tên mặt hàng không được để trống",
        "Đã đổi giá cà CHUA",
        "Lỗi: Không có mặt hàng Không có",
        "Lỗi: Số mặt hàng phải từ 1 đến 6",
        "4. Cà chua - 30000 đ/kg",
        "Lỗi: Vui lòng chọn chức năng từ 1 đến 5",
        "Đã thoát. Số mặt hàng: 6",
    ]
    for expected in expected_messages:
        _check(expected in output, "CLI thieu thong bao: " + expected)


def main():
    tests = [
        test_du_lieu_mau_va_selection_sort,
        test_them_va_doi_gia_hop_le_va_sai,
        test_dai_re_nhat_va_quy_mo,
        test_chay_cli_voi_du_lieu_sai,
    ]
    for index, test in enumerate(tests, start=1):
        test()
        print(f"Mục {index}/4: ĐẠT - {test.__name__}")
    print("Tất cả 4 mục kiểm tra đều đạt.")


if __name__ == "__main__":
    main()
