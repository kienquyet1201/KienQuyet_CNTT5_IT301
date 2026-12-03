import copy

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return copy.deepcopy(SAMPLE_STAFF)


def find_staff(staff, staff_id):
    target_id = str(staff_id).strip().upper()
    for employee in staff:
        if employee[0] == target_id:
            return employee
    return None


def rank_staff(staff):
    return sorted(staff, key=lambda employee: employee[2], reverse=True)


def add_sales(staff, staff_id, amount):
    target_id = str(staff_id).strip().upper()
    employee = find_staff(staff, target_id)
    if employee is None:
        raise ValueError(f"Không có nhân viên {target_id}")

    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        raise ValueError("Doanh số phải là số nguyên dương")

    employee[2] += amount
    return employee


def remove_staff(staff, staff_id):
    target_id = str(staff_id).strip().upper()
    for index, employee in enumerate(staff):
        if employee[0] == target_id:
            return staff.pop(index)
    raise ValueError(f"Không có nhân viên {target_id}")


def best_and_worst(staff):
    if not staff:
        return None, None

    best_emp = staff[0]
    worst_emp = staff[0]

    for employee in staff[1:]:
        if employee[2] > best_emp[2]:
            best_emp = employee
        if employee[2] < worst_emp[2]:
            worst_emp = employee

    return best_emp, worst_emp


def count_kpi(staff, kpi_threshold):
    if isinstance(kpi_threshold, bool) or not isinstance(kpi_threshold, int) or kpi_threshold <= 0:
        raise ValueError("Ngưỡng KPI phải là số nguyên dương")

    passed_count = 0
    for employee in staff:
        if employee[2] >= kpi_threshold:
            passed_count += 1
    return passed_count


def average_sales(staff):
    if not staff:
        return 0.0

    total_sales = 0
    for employee in staff:
        total_sales += employee[2]
    return total_sales / len(staff)