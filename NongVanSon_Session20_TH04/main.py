"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 06:55 | VP1003"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    offices = make_offices()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for number, (name, parcels) in enumerate(offices, 1):
                    print(f"{number}. {name}: {len(parcels)} bưu phẩm")
            elif choice == "2":
                office = input("Bưu cục số: ")
                code = input("Mã bưu phẩm: ")
                time = input("Giờ nhận (HH:MM): ")
                code, name = add_parcel(offices, office, code, time)
                print(f"Đã nhận {code} tại bưu cục {name}")
            elif choice == "3":
                rows, count = merge_all(offices)
                show_rows(rows)
                print(f"Tổng {len(rows)} bưu phẩm, {count} phép so sánh")
            elif choice == "4":
                start = input("Giờ bắt đầu (HH:MM): ")
                end = input("Giờ kết thúc (HH:MM): ")
                rows = in_window(offices, start, end)
                if rows:
                    show_rows(rows)
                else:
                    print("Không có bưu phẩm trong khung giờ này")
            elif choice == "5":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
