"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    cleaned_text = text.strip()
    parts = cleaned_text.split()
    if len(parts) != 2:
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned_text}")

    sku_part, qty_part = parts[0], parts[1]
    sku = sku_part.upper()

    # Kiểm tra SKU có độ dài 4-10 và chỉ gồm chữ cái hoặc chữ số ASCII
    if not (4 <= len(sku) <= 10 and sku.isascii() and sku.isalnum()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned_text}")

    # Kiểm tra phần số lượng bắt đầu bằng x hoặc X và theo sau là chữ số nguyên dương
    if len(qty_part) < 2 or qty_part[0] not in ("x", "X"):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned_text}")

    qty_str = qty_part[1:]
    if not (qty_str.isascii() and qty_str.isdigit()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned_text}")

    quantity = int(qty_str)
    if not (1 <= quantity <= 50):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned_text}")

    return sku, quantity


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, quantity = parse_line(text)
    new_quantity = cart.get(sku, 0) + quantity
    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

    cart[sku] = new_quantity
    return sku, new_quantity


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    raw_lines = pasted.split(";")
    parsed_items = []

    # Bước 1: Kiểm tra cú pháp tất cả các dòng trước
    for raw_line in raw_lines:
        parsed_items.append(parse_line(raw_line))

    # Bước 2: Kiểm tra giới hạn tối đa 50 cái cho từng SKU (kể cả khi trùng nhau trong đoạn dán)
    pending_totals = {}
    for sku, quantity in parsed_items:
        current_total = pending_totals.get(sku, cart.get(sku, 0)) + quantity
        if current_total > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        pending_totals[sku] = current_total

    # Bước 3: Tất cả hợp lệ mới cập nhật vào giỏ hàng thật
    for sku, quantity in parsed_items:
        cart[sku] = cart.get(sku, 0) + quantity

    return len(parsed_items)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    report = []
    for n in sizes:
        sku_list = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(sku_list)
        sku_dict = {sku: 1 for sku in sku_list}
        report.append((n, sys.getsizeof(sku_list), sys.getsizeof(sku_set), sys.getsizeof(sku_dict)))
    return report
