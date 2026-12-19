"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""

    shop = Shop()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        # Kiểm tra lựa chọn menu
        if choice not in ("1", "2", "3", "4", "5"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        # 1. Xem giá khuyến mãi
        if choice == "1":
            print("Công thức:", shop.formula)

            for ma, ten, gia_goc, gia_khuyen_mai in promo_prices(shop):
                print(
                    f"{ma} | {ten} | {money(gia_goc)} -> {money(gia_khuyen_mai)}"
                )

        # 2. Đổi công thức
        elif choice == "2":
            text = input("Nhập công thức mới: ")

            try:
                formula = set_formula(shop, text)
                print("Đã áp dụng:", formula)
            except ValueError as error:
                print("Lỗi:", error)

        # 3. Thử công thức với một giá
        elif choice == "3":
            print("\n===== CHỌN GIẢI PHÁP =====")
            print("1. Giải pháp 1")
            print("2. Giải pháp 2")

            method = input("Chọn giải pháp: ").strip()

            if method not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            text = input("Nhập công thức: ")
            price_text = input("Nhập giá gốc: ")

            try:
                price = int(price_text)

                if method == "1":
                    result = eval_v1(text, price)
                else:
                    result = eval_v2(text, price)

                print("Kết quả:", money(result))

            except ValueError as error:
                print("Lỗi:", error)

        # 4. Đo so sánh hai giải pháp
        elif choice == "4":
            print("\n===== SO SÁNH HIỆU NĂNG =====")
            print(f"{'Số toán tử':<15}{'Giải pháp 1 (ms)':<22}{'Giải pháp 2 (ms)'}")

            for n, time_v1, time_v2 in benchmark(SIZES):
                print(f"{n:<15}{time_v1:<22.3f}{time_v2:.3f}")

        # 5. Thoát
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break


if __name__ == "__main__":
    main()

