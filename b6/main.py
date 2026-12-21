"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo giỏ hàng ban đầu với 2 sản phẩm mặc định
    cart = {"SRM0101": 2, "TONER22": 1}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            if not cart:
                print("Giỏ hàng trống.")
            else:
                items_text = ", ".join(f"{sku} x{qty}" for sku, qty in cart.items())
                print(items_text)

        elif choice == "2":
            line = input("Sản phẩm: ")
            try:
                sku, new_qty = add_item(cart, line)
                print(f"Giỏ có {sku} x{new_qty}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            sku_text = input("Sản phẩm cần bỏ: ")
            try:
                remove_item(cart, sku_text)
                print("Đã bỏ 1 sản phẩm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            pasted = input("Dán nhiều dòng (cách nhau dấu ;): ")
            try:
                count = merge_lines(cart, pasted)
                print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("n | list (byte) | set (byte) | dict (byte)")
            for n, list_bytes, set_bytes, dict_bytes in memory_report(SIZES):
                print(f"{n} | {list_bytes} | {set_bytes} | {dict_bytes}")

        elif choice == "6":
            print("Đã lưu giỏ hàng. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
