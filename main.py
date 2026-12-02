"""Giao diện dòng lệnh cho quầy check-in Vietjet VJ123."""
from check_in import (
    make_passengers, format_passenger, parse_count, first_k, last_k,
    find_linear, find_early_stop, check_in, baggage_stats
)


def show_passengers(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        selected = passengers
    elif choice in ("2", "3"):
        try:
            k = parse_count(input("Số hành khách: "))
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        selected = first_k(passengers, k) if choice == "2" else last_k(passengers, k)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    for index, passenger in enumerate(selected, 1):
        print(f"{index}. {format_passenger(passenger)}")
    if choice == "1":
        print(f"Tổng: {len(passengers)} hành khách")


def search_passenger(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    code = input("Mã đặt chỗ: ").strip().upper()
    finder = find_linear if choice == "1" else find_early_stop
    passenger, comparisons = finder(passengers, code)
    label = "Tìm tuần tự" if choice == "1" else "Tìm có dừng sớm"
    if passenger is None:
        print(f"{label}: không có {code} (so sánh {comparisons} mã).")
    else:
        print(f"{label}: {format_passenger(passenger)} (so sánh {comparisons} mã).")


def add_passenger(passengers):
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg = input("Hành lý ký gửi (kg): ")
    try:
        position = check_in(passengers, code, name, kg)
        normalized_code = code.strip().upper()
        print(f"Đã check-in {normalized_code} ở vị trí {position}/{len(passengers)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def show_baggage_stats(passengers):
    total_kg, over_limit = baggage_stats(passengers)
    print(f"Tổng hành lý: {total_kg} kg. Vượt 20 kg: {over_limit} hành khách.")


def main():
    passengers = make_passengers()
    while True:
        print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
        print("1. Xem danh sách hành khách")
        print("2. Check-in hành khách")
        print("3. Tra cứu mã đặt chỗ")
        print("4. Thống kê hành lý")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_passengers(passengers)
        elif choice == "2":
            add_passenger(passengers)
        elif choice == "3":
            search_passenger(passengers)
        elif choice == "4":
            show_baggage_stats(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
