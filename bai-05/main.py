"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    raw_k = input("Số lượt cần xem: ").strip()
    if not raw_k.isdigit() or int(raw_k) == 0:
        print("Lỗi: Số lượt phải là số nguyên dương.")
        return

    k = int(raw_k)
    recent = latest(logs, k)
    idx = 0
    while idx < len(recent):
        entry = recent[idx]
        print(f"{idx + 1}. {to_text(entry[1])} | {entry[0]}")
        idx += 1


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        entry = add_swipe(logs, card, time_text)
        print(f"Đã ghi lượt {entry[0]} lúc {to_text(entry[1])}. Tổng {len(logs)} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}.")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()

    match sub_choice:
        case "1":
            raw_card = input("Mã thẻ: ").strip().upper()
            if len(raw_card) != 6 or raw_card[:2] != "VT" or not (raw_card[2:].isdigit() and raw_card[2:].isascii()):
                print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số.")
                return
            total = count_card(logs, raw_card)
            print(f"Thẻ {raw_card} quẹt {total} lượt.")
        case "2":
            hour, total = busiest_hour(logs)
            if hour is None:
                print("Chưa có lượt quẹt nào.")
            else:
                print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {total} lượt.")
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    rows = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    prev_card = None
    prev_hour = None
    for n, t_card, t_hour in rows:
        if prev_card is None:
            card_str = f"{t_card:.2f}"
            hour_str = f"{t_hour:.2f}"
        else:
            ratio_card = t_card / prev_card if prev_card > 0 else 0.0
            ratio_hour = t_hour / prev_hour if prev_hour > 0 else 0.0
            card_str = f"{t_card:.2f} (x{ratio_card:.1f})"
            hour_str = f"{t_hour:.2f} (x{ratio_hour:.1f})"
        print(f"{n} | {card_str} | {hour_str}")
        prev_card = t_card
        prev_hour = t_hour


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                latest_menu(logs)
            case "2":
                add_menu(logs)
            case "3":
                search_menu(logs)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()