
"""Nghiệp vụ theo dõi giá đóng cửa cổ phiếu SSI."""

import sys
import timeit

SAMPLE = [
    97500, 98200, 96800, 95400, 99100,
    101300, 100200, 102800, 101900, 103500
]


def make_prices():
    """Trả về bản sao giá 10 phiên mẫu."""
    return SAMPLE[:]


def make_big_prices(n):
    """Tạo dữ liệu giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    # Kiểm tra giá nhập phải là số nguyên
    text = str(text).strip()

    if not text.isdigit():
        raise ValueError(
            "Giá phải là số nguyên từ 1.000 đến 10.000.000"
        )

    price = int(text)

    # Kiểm tra giới hạn giá
    if price < 1000 or price > 10000000:
        raise ValueError(
            "Giá phải là số nguyên từ 1.000 đến 10.000.000"
        )

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    # Kiểm tra số phiên cần xem
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    if not prices:
        return [], None

    # Lấy k phiên gần nhất
    recent = prices[-k:]

    # Tính trung bình làm tròn xuống
    average = sum(recent) // len(recent)

    return recent, average


def best_trade(prices):
    # Không đủ hai phiên thì không thể mua và bán
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_index = 1

    best_profit = 0
    best_buy = 0
    best_sell = 0

    # Duyệt từng phiên đúng một lần
    for index in range(1, len(prices)):
        current_price = prices[index]

        # Tính lãi nếu mua ở giá thấp nhất trước đó
        profit = current_price - min_price

        # Chỉ cập nhật khi lãi lớn hơn
        # Giữ kết quả cũ nếu bằng nhau để ưu tiên bán sớm
        if profit > best_profit:
            best_profit = profit
            best_buy = min_index
            best_sell = index + 1

        # Cập nhật giá thấp nhất
        # Dùng < thay vì <= để giữ phiên mua sớm nhất
        if current_price < min_price:
            min_price = current_price
            min_index = index + 1

    if best_profit <= 0:
        return None

    return best_buy, best_sell, best_profit


def benchmark(sizes, number=5):
    results = []

    for n in sizes:
        # Tạo dữ liệu kiểm tra
        prices = make_big_prices(n)

        # Đo thời gian trung bình mỗi lần chạy
        elapsed = timeit.timeit(
            lambda: best_trade(prices),
            number=number
        )

        milliseconds = elapsed * 1000 / number

        # Đo bộ nhớ của list
        memory_size = sys.getsizeof(prices)

        results.append((n, milliseconds, memory_size))

    return results
