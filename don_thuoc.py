
import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    return [o[:] for o in SAMPLE]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    # Chuẩn hóa mã đơn
    code = code.strip().upper()

    if not re.fullmatch(r"PC\d{4}", code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0 or str(amount) != str(amount_text).strip():
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    # Dồn các đơn MOI lên đầu
    write_index = 0
    assignments = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]
                assignments += 1

            write_index += 1

    return write_index, assignments


def drop_cancelled(orders):
    # Dồn các đơn MOI lên đầu
    kept, _ = compact(orders)

    # Cắt phần đuôi chứa đơn HUY
    removed = len(orders) - kept
    del orders[kept:]

    return removed


def merge_duplicates(orders):
    # Gộp các đơn trùng mã đứng liền nhau
    if not orders:
        return 0

    write_index = 1

    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]

            write_index += 1

    removed = len(orders) - write_index
    del orders[write_index:]

    return removed


def reverse_in_place(orders):
    # Đảo danh sách bằng hai chỉ số
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
