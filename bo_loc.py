"""Bộ lọc sắp xếp Tiki theo nhiều tiêu chí bằng sorted ổn định."""

FIELDS = {
    "giá": 2,
    "đánh giá": 3,
    "đã bán": 4,
    "tên": 1,
}

ALLOWED = (
    "giá tăng",
    "giá giảm",
    "đánh giá giảm",
    "đã bán giảm",
    "tên tăng",
)


def make_products():
    """Tạo danh sách sản phẩm mẫu theo thứ tự đăng bán."""
    return [
        ["TK01", "Tai nghe Sony", 890, 4.8, 1200],
        ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
        ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500],
        ["TK04", "Chuột Logitech", 590, 4.7, 2100],
        ["TK05", "Bàn phím Akko", 1290, 4.8, 900],
        ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500],
    ]


def parse_criteria(text):
    """Chuẩn hóa chuỗi tiêu chí và kiểm tra lỗi theo thứ tự xuất hiện."""
    criteria = []

    for part in text.split(","):
        cleaned_part = " ".join(part.split()).lower()
        if cleaned_part:
            criteria.append(cleaned_part)

    seen_criteria = set()
    used_fields = {}

    for criterion in criteria:
        if criterion not in ALLOWED:
            raise ValueError(f"Tiêu chí không hợp lệ: {criterion}")

        if criterion in seen_criteria:
            raise ValueError(f"Tiêu chí bị lặp: {criterion}")

        field_name, direction = criterion.rsplit(" ", 1)

        if field_name in used_fields:
            raise ValueError(f"Tiêu chí mâu thuẫn: {criterion}")

        seen_criteria.add(criterion)
        used_fields[field_name] = direction

    if not criteria:
        raise ValueError("Cần ít nhất một tiêu chí")

    return criteria


def sort_products(products, criteria):
    """Trả về danh sách mới; tiêu chí đầu tiên có độ ưu tiên cao nhất."""
    ordered_products = list(products)

    # sorted ổn định nên xếp từ tiêu chí phụ nhất đến tiêu chí chính nhất.
    for criterion in reversed(criteria):
        field_name, direction = criterion.rsplit(" ", 1)
        field_index = FIELDS[field_name]

        descending = False
        if direction == "giảm":
            descending = True

        ordered_products = sorted(
            ordered_products,
            key=lambda product: product[field_index],
            reverse=descending,
        )

    return ordered_products


def add_product(products, name, price_text, rating_text, sold_text):
    """Kiểm tra dữ liệu và thêm sản phẩm với mã TK kế tiếp."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")

    cleaned_price = price_text.strip()
    if not cleaned_price.isdigit():
        raise ValueError(
            "Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)"
        )

    price = int(cleaned_price)
    if price < 1 or price > 100000:
        raise ValueError(
            "Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)"
        )

    cleaned_rating = rating_text.strip()
    rating_parts = cleaned_rating.split(".")
    valid_rating_format = False

    if len(rating_parts) == 2:
        whole_part = rating_parts[0]
        decimal_part = rating_parts[1]

        if (
            len(whole_part) == 1
            and len(decimal_part) == 1
            and whole_part.isdigit()
            and decimal_part.isdigit()
        ):
            valid_rating_format = True

    if not valid_rating_format:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    rating = float(cleaned_rating)
    if rating < 1.0 or rating > 5.0:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    cleaned_sold = sold_text.strip()
    if not cleaned_sold.isdigit():
        raise ValueError("Số đã bán phải là số nguyên không âm")

    sold = int(cleaned_sold)

    largest_code_number = 0
    for product in products:
        code = product[0]
        if code.startswith("TK") and code[2:].isdigit():
            code_number = int(code[2:])
            if code_number > largest_code_number:
                largest_code_number = code_number

    next_code = f"TK{largest_code_number + 1:02d}"
    products.append([next_code, cleaned_name, price, rating, sold])

    return next_code
