"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if (not bills):
        print("Chưa có hóa đơn nào.")
        return
    
    for idx, item in enumerate(bills, start=1):
        print(f"{idx}. {money(item)}")

    point = total_points(bills)

    print(f"Điểm: {point} - Hạng: {tier(point)}")

def add_bill_main(bills: list):
    money_bill = input("Số tiền hóa đơn (đồng): ")
    
    money_bill = add_bill(bills, money_bill)

    if (money_bill):
        print(f"Đã thêm hóa đơn {money(money_bill)}. Điểm mới: {total_points(bills)}.")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    try: 
        threshold = int(input("Ngưỡng (đồng): "))

        if (threshold < 1000):
            print("Ngưỡng phải >= 1000")
            return
    except ValueError:
        print("Ngưỡng phải là số nguyên dương.")
        return

    count = count_big(bills, threshold)

    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên")

def max_bills(bills):
    max = largest(bills)
    print(f"Hóa đơn lớn nhất: {money(max)}")



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_history(bills)
            case "2":
                add_bill_main(bills)
            case "3":
                count_menu(bills)
            case "4":
                max_bills(bills)
            case "5":
                print("Bye Bye")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5")


if __name__ == "__main__":
    main()
