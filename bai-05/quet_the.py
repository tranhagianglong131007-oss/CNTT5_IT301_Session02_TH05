"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    msg = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    if not isinstance(text, str):
        raise ValueError(msg)

    clean = text.strip()
    if len(clean) != 5 or clean[2] != ":":
        raise ValueError(msg)

    hour_str, minute_str = clean[:2], clean[3:]
    if not (hour_str.isdigit() and hour_str.isascii() and minute_str.isdigit() and minute_str.isascii()):
        raise ValueError(msg)

    hour = int(hour_str)
    minute = int(minute_str)
    if hour > 23 or minute > 59:
        raise ValueError(msg)

    return hour * 60 + minute


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if k <= 0:
        return []
    result = []
    idx = len(logs) - 1
    while idx >= 0 and len(result) < k:
        result.append(logs[idx][:])
        idx -= 1
    return result


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    card_msg = "Mã thẻ phải gồm VT và 4 chữ số"
    if not isinstance(card, str):
        raise ValueError(card_msg)

    clean_card = card.strip().upper()
    if len(clean_card) != 6 or clean_card[:2] != "VT" or not (clean_card[2:].isdigit() and clean_card[2:].isascii()):
        raise ValueError(card_msg)

    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")

    entry = [clean_card, minute]
    logs.append(entry)
    return entry


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    clean_card = card.strip().upper()
    total = 0
    for entry in logs:
        if entry[0].upper() == clean_card:
            total += 1
    return total


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return None, 0

    counts = [0] * 24
    for entry in logs:
        counts[entry[1] // 60] += 1

    best_hour = 0
    best_count = counts[0]
    hour = 1
    while hour < 24:
        if counts[hour] > best_count:
            best_count = counts[hour]
            best_hour = hour
        hour += 1
    return best_hour, best_count


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    results = []
    for n in sizes:
        big_logs = make_big_logs(n)
        t_card = timeit.timeit(lambda: count_card(big_logs, "VT1000"), number=number) * 1000 / number
        t_hour = timeit.timeit(lambda: busiest_hour(big_logs), number=number) * 1000 / number
        results.append((n, t_card, t_hour))
    return results