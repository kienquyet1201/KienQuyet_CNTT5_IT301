import copy
import timeit

RECURSION_SAFE = 500

SAMPLE_TXS = [
    ["ZP001", "NAP", 200000],
    ["ZP002", "NAP", 350000],
    ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 50000],
    ["ZP005", "CHI", 45000],
    ["ZP006", "CHI", 24000],
]


def make_txs():
    return copy.deepcopy(SAMPLE_TXS)


def make_big_txs(n):
    txs = []
    for index in range(n):
        tx_id = f"ZP{index + 1:05d}"
        tx_type = "NAP" if index % 2 == 0 else "CHI"
        amount = 10000 if tx_type == "NAP" else 5000
        txs.append([tx_id, tx_type, amount])
    return txs


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, index=0):
    if index >= len(txs):
        return 0
    tx_type = txs[index][1]
    amount = txs[index][2]
    delta = amount if tx_type == "NAP" else -amount
    return delta + net_rec(txs, index + 1)


def net_loop(txs):
    total = 0
    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]
    return total


def balance(txs):
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs, 0), "đệ quy"
    return net_loop(txs), "vòng lặp"


def largest_spend(txs, index=0):
    if index >= len(txs):
        return None
    rest_best = largest_spend(txs, index + 1)
    current = txs[index]
    if current[1] != "CHI":
        return rest_best
    if rest_best is None or current[2] >= rest_best[2]:
        return current
    return rest_best


def parse_amount(amount):
    if isinstance(amount, bool):
        raise ValueError("Số tiền phải là số nguyên dương")
    if isinstance(amount, str):
        text = amount.strip()
        if not text or not text.isdigit():
            raise ValueError("Số tiền phải là số nguyên dương")
        value = int(text)
    elif isinstance(amount, int):
        value = amount
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if value <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return value


def add_tx(txs, tx_type, amount):
    clean_type = str(tx_type).strip().upper()
    if clean_type not in ("NAP", "CHI"):
        raise ValueError("Loại giao dịch phải là NAP hoặc CHI")

    value = parse_amount(amount)
    current_balance, _ = balance(txs)
    if clean_type == "CHI" and value > current_balance:
        raise ValueError(f"Số dư không đủ: còn {format_vnd(current_balance)}")

    next_num = len(txs) + 1
    tx_id = f"ZP{next_num:03d}" if next_num < 1000 else f"ZP{next_num}"
    new_tx = [tx_id, clean_type, value]
    txs.append(new_tx)
    new_balance = current_balance + value if clean_type == "NAP" else current_balance - value
    return new_tx, new_balance


def benchmark(sizes=(200, 400, 800), number=1000):
    results = []
    for n in sizes:
        sample = make_big_txs(n)
        rec_ms = timeit.timeit(lambda: net_rec(sample, 0), number=number) * 1000 / number
        loop_ms = timeit.timeit(lambda: net_loop(sample), number=number) * 1000 / number
        results.append((n, rec_ms, loop_ms))
    return results


def recursion_fails(n=5000):
    sample = make_big_txs(n)
    try:
        net_rec(sample, 0)
        return False
    except RecursionError:
        return True
