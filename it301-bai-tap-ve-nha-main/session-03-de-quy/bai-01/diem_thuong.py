def streak_points(n):
    if n == 0:
        return 0
    return streak_points(n - 1) + 100 * n


def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


for amount in [7, 45000, 1250000]:
    print(f"Số chữ số của {amount}:", count_digits(amount))
for n in [1, 3, 7, 0]:
<<<<<<< HEAD
    print(f"Chuỗi {n} ngày:", streak_points(n), "điểm")
=======
    print(f"Chuỗi {n} ngày:", streak_points(n), "điểm")
>>>>>>> 8e82b99 (nop btvn ss5)
