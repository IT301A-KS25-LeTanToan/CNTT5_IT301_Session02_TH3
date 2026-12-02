"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg".""""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã gồm 2 chữ cái rồi 3 chữ số."""
    code = text.strip().upper()
    if (len(code) != 5 or not code[:2].isalpha()
            or not code[2:].isdigit() or not code.isascii()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương."""
    try:
        count = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số hành khách phải là số nguyên dương")
    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    """List k hành khách đầu; không làm đổi danh sách ban đầu."""
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự; không làm đổi danh sách ban đầu."""
    if k <= 0:
        return []
    if k >= len(passengers):
        return passengers[:]
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối; trả về hành khách và số lần so sánh mã."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm từ đầu và dừng khi gặp mã lớn hơn mã cần tìm."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
        if passenger[0] > code:
            return None, comparisons
    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách đúng vị trí; dữ liệu sai làm danh sách giữ nguyên."""
    code = normalize_code(code_text)

    for passenger in passengers:
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Họ tên không được để trống")

    try:
        kg = int(kg_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    passenger = [code, name.strip(), kg]
    position = 0
    while position < len(passengers) and passengers[position][0] < code:
        position += 1
    passengers.insert(position, passenger)
    return position + 1


def baggage_stats(passengers):
    """Trả về tổng kg và số khách có hành lý vượt giới hạn; không tạo list phụ."""
    total_kg = 0
    over_limit = 0
    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit
