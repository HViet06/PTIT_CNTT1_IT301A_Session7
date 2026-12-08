
"""Chương trình menu theo dõi giá cổ phiếu SSI."""

from gia_co_phieu import (
    make_prices,
    money,
    add_price,
    recent_average,
    best_trade,
    benchmark
)

SIZES = (50000, 100000, 200000)


def show_menu():
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def show_benchmark():
    # Chạy đo hiệu năng
    results = benchmark(SIZES)

    print("n | best_trade (ms) | getsizeof list giá (byte)")

    previous_time = None

    for n, milliseconds, memory_size in results:
        if previous_time is None:
            print(f"{n} | {milliseconds:.2f} | {memory_size}")
        else:
            ratio = milliseconds / previous_time
            print(
                f"{n} | {milliseconds:.2f} (x{ratio:.1f}) | {memory_size}"
            )

        previous_time = milliseconds


def main():
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                text = input("Giá đóng cửa (đồng): ")

                count = add_price(prices, text)

                print(f"Đã thêm phiên {count}.")

            elif choice == "2":
                k_text = input("Số phiên: ").strip()

                # Kiểm tra k là số nguyên dương
                if not k_text.isdigit() or int(k_text) <= 0:
                    raise ValueError(
                        "Số phiên phải là số nguyên dương"
                    )

                k = int(k_text)

                recent, average = recent_average(prices, k)

                if not recent:
                    print("Chưa có dữ liệu giá.")
                else:
                    print(", ".join(money(price) for price in recent))
                    print(
                        f"Trung bình {len(recent)} phiên: {money(average)}"
                    )

            elif choice == "3":
                result = best_trade(prices)

                if result is None:
                    print("Không có cách mua bán nào có lãi.")
                else:
                    buy, sell, profit = result

                    print(
                        f"Mua phiên {buy}, bán phiên {sell}: "
                        f"lãi {money(profit)} mỗi cổ phiếu."
                    )

            elif choice == "4":
                show_benchmark()

            elif choice == "5":
                print(
                    "Lưu ý: số liệu chỉ để học, "
                    "không phải khuyến nghị đầu tư. Tạm biệt!"
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
