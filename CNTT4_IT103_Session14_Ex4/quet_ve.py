"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    # Chuẩn hóa mã để không phân biệt hoa thường và bỏ khoảng trắng thừa.
    code = code_text.strip().upper()

    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)
    if code in scanned:
        raise ValueError("Vé " + code + " đã quét, ghế " + tickets[code])

    scanned.add(code)
    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    # Vé đã vào phòng không thể hoàn lại.
    code = code_text.strip().upper()
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")
    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)

    # Xóa vé khỏi suất chiếu để ghế được mở bán lại.
    return tickets.pop(code)


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return "Đã vào " + str(len(scanned)) + "/" + str(len(tickets)) + " khách"


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    waiting = []
    # Duyệt vé theo thứ tự bán, chỉ lấy vé chưa được quét.
    for code, seat in tickets.items():
        if code not in scanned:
            waiting.append(code + " (" + seat + ")")
    return waiting
