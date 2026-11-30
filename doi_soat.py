"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Sắp xếp hai danh sách mã đã chuẩn hóa rồi so sánh.

    Độ phức tạp: O(n log n) thời gian và O(n) bộ nhớ phụ.
    """
    if len(ours) != len(carrier):
        return False

    normalized_ours = sorted(normalize_code(code) for code in ours)
    normalized_carrier = sorted(normalize_code(code) for code in carrier)
    return normalized_ours == normalized_carrier


def same_orders_v2(ours, carrier):
    """Ghép từng mã với một vị trí chưa dùng ở danh sách vận chuyển.

    Độ phức tạp: O(n^2) thời gian và O(n) bộ nhớ phụ.
    """
    if len(ours) != len(carrier):
        return False

    used = [False] * len(carrier)

    for code in ours:
        normalized_code = normalize_code(code)
        found = False

        for index, carrier_code in enumerate(carrier):
            if not used[index] and normalized_code == normalize_code(carrier_code):
                used[index] = True
                found = True
                break

        if not found:
            return False

    return True


def reconcile_message(ours, carrier):
    """Trả thông báo đối soát bằng giải pháp sắp xếp O(n log n).

    Độ phức tạp: O(n log n) thời gian và O(n) bộ nhớ phụ.
    """
    if not ours and not carrier:
        return "Chưa có đơn để đối soát."

    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."

    if same_orders_v1(ours, carrier):
        return f"Khớp {len(ours)} đơn."

    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)
