"""Chương trình menu dòng lệnh lịch giao đơn Long Châu. Chạy: python main.py"""
from don_giao import make_sources, add_order, merge_orders, earliest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 07:45 | LC1002"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    inventory_A, inventory_B = make_sources()
    while True:
        show_menu()
        choice = input(">>Nhập lựa chọn của bạn (1-5): ")
        try:
            match choice:
                case "1":
                    print("Kho A (Quận 1):")
                    show_rows(inventory_A)
                    print("Kho B (Thủ Đức):")
                    show_rows(inventory_B)
                case "2":
                    store = input("Kho (A/B): ").strip().upper()
                    match store:
                        case "A":
                            code = input("Mã đơn: ")
                            time = input("Giờ giao (HH:MM): ")
                            result = add_order(inventory_A, inventory_B, code, time)
                            print(f"Đã thêm {result} vào kho {store}")
                        case "B":
                            code = input("Mã đơn: ")
                            time = input("Giờ giao (HH:MM): ")
                            result = add_order(inventory_B, inventory_A, code, time)
                            print(f"Đã thêm {result} vào kho {store}")
                        case _:
                            raise ValueError("Kho phải là A hoặc B")
                case "3":
                    rows, count = merge_orders(inventory_A, inventory_B)
                    show_rows(rows)
                    print(f"Tổng {len(rows)} đơn, {count} phép so sánh")
                case "4":
                    k_text = input("Số đơn: ")
                    rows = earliest(inventory_A, inventory_B, k_text)
                    show_rows(rows)
                case "5":
                    total = len(inventory_A) + len(inventory_B)
                    print(f"Đang có {total} đơn. Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()
