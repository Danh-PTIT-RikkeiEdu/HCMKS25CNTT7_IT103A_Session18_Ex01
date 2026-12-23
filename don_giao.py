"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [
        ("07:45", "LC1002"),
        ("09:30", "LC1004"),
        ("10:00", "LC1005"),
        ("13:20", "LC1007"),
    ]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if (
        not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit())
        or int(t[3:]) > 59
        or not "06:00" <= t <= "22:00"
    ):
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code: str):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    valid_code = code.strip().upper()
    if not (
        (len(valid_code) == 6)
        and (valid_code.startswith("LC"))
        and (valid_code[2:].isascii() and valid_code[2:].isdigit())
    ):
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")
    return valid_code


def add_order(store: list, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.

    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    valid_code = check_code(code)
    valid_time = check_time(time_text)
    for i in range(len(store)):
        if store[i][1] == valid_code:
            raise ValueError("Mã đơn đã có: " + valid_code)
    for i in range(len(other)):
        if other[i][1] == valid_code:
            raise ValueError("Mã đơn đã có: " + valid_code)
    if store and store[-1][0] > valid_time:
        raise ValueError("Giờ giao không được sớm hơn đơn cuối của kho (" + store[-1][0] + ")")
    store.append((valid_time, valid_code))
    return valid_code

def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    result = []
    i = 0
    j = 0
    count = 0
    while i < len(store_a) and j < len(store_b):
        count += 1
        if store_a[i][0] <= store_b[j][0]:
            result.append(store_a[i])
            i += 1
        else:
            result.append(store_b[j])
            j += 1
    while i < len(store_a):
        result.append(store_a[i])
        i += 1
    while j < len(store_b):
        result.append(store_b[j])
        j += 1
    return result, count


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    merged, _ = merge_orders(store_a, store_b)
    s = k_text.strip()
    if not s.isdigit() or int(s) < 1 or int(s) > len(merged):
        raise ValueError("Số đơn phải từ 1 đến " + str(len(merged)))
    return merged[:int(s)]
