"""Nghiệp vụ công thức giá khuyến mãi dạng hậu tố trên Haravan.

Công thức viết dạng hậu tố (toán tử đứng sau hai toán hạng, không cần ngoặc), các phần cách nhau bằng khoảng trắng:
số nguyên không âm, biến gia (giá gốc), toán tử + - * / (/ là chia lấy phần nguyên //).
Ví dụ "gia 90 * 100 /" là giảm 10%; "gia 20000 -" là giảm 20.000đ.
"""
import timeit

OPS = ("+", "-", "*", "/")
INVALID = "Biểu thức không hợp lệ"
DIV_ZERO = "Không chia được cho 0"


def to_tokens(text, price):
    """Có sẵn. Tách công thức thành list: số (int) hoặc toán tử (str); gia thay bằng price. Phần lạ hoặc công thức trống báo
    ValueError(INVALID)."""
    parts = text.split()
    if not parts:
        raise ValueError(INVALID)
    tokens = []
    for part in parts:
        if part == "gia":
            tokens.append(price)
        elif part.isdigit():
            tokens.append(int(part))
        elif part in OPS:
            tokens.append(part)
        else:
            raise ValueError(INVALID)
    return tokens


def apply(op, a, b):
    """Có sẵn. a op b; chia cho 0 báo ValueError(DIV_ZERO)."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise ValueError(DIV_ZERO)
    return a // b


def eval_v1(text, price):
    """Giải pháp 1. Giá trị công thức với gia = price. Lỗi: ValueError(INVALID) khi phần lạ, thiếu toán hạng, thừa toán hạng;
    ValueError(DIV_ZERO) khi chia cho 0 (xét theo thứ tự tính từ trái sang phải). Không làm đổi gì ngoài biến cục bộ."""
     # Bước 1: Chuyển công thức thành danh sách token
    values = to_tokens(text, price)

    # Bước 2: Lặp đến khi không còn toán tử
    while True:
        operator_index = -1

        # Tìm toán tử đầu tiên từ trái sang phải
        for i in range(len(values)):
            if values[i] in OPS:
                operator_index = i
                break

        # Không còn toán tử thì dừng
        if operator_index == -1:
            break

        # Phải có đủ hai toán hạng trước toán tử
        if operator_index < 2:
            raise ValueError(INVALID)
          
        # Lấy hai toán hạng và toán tử
        a = values[operator_index - 2]
        b = values[operator_index - 1]
        op = values[operator_index]

        # Kiểm tra hai toán hạng
        if not isinstance(a, int) or not isinstance(b, int):
            raise ValueError(INVALID)

        # Tính kết quả bằng hàm có sẵn
        result = apply(op, a, b)

        # Thay ba phần tử bằng kết quả
        values = (
            values[:operator_index - 2]
            + [result]
            + values[operator_index + 1:]
        )

    # Bước 3: Kiểm tra kết quả cuối cùng
    if len(values) != 1 or not isinstance(values[0], int):
        raise ValueError(INVALID)

    return values[0]



def eval_v2(text, price):
    """Giải pháp 2: cùng kết quả, cùng lỗi, cách làm khác, nhanh hơn rõ rệt; công thức 200.001 phần trong 1 giây."""
    values = to_tokens(text, price)
    result = []
    for value in values:
        if value not in OPS:
            result.append(value)
        else:
            if len(result) < 2:
                raise ValueError(INVALID)
            b = result.pop()
            a = result.pop()
            kq = apply(value, a, b)
            result.append(kq)
    if len(result) != 1 or not isinstance(result[0], int):
        raise ValueError(INVALID)
    return result[0]



class Shop:
    """Có sẵn. Sản phẩm (mã, tên, giá gốc) và công thức đang áp dụng."""

    def __init__(self):
        self.products = [("SP01", "Áo thun", 250000), ("SP02", "Quần jean", 480000), ("SP03", "Mũ lưỡi trai", 120000)]
        self.formula = "gia"


def money(value):
    """Có sẵn. 225000 -> "225.000đ"."""
    return ("-" if value < 0 else "") + f"{abs(value):,}".replace(",", ".") + "đ"


def set_formula(shop, text):
    """Đổi công thức và kiểm tra giá khuyến mãi của tất cả sản phẩm."""

    formula = " ".join(text.split())

    for ma, ten, gia_goc in shop.products:
        gia_khuyen_mai = eval_v2(formula, gia_goc)

        if gia_khuyen_mai < 0:
            raise ValueError(f"Giá sau khuyến mãi của {ma} bị âm")

    shop.formula = formula
    return formula

def promo_prices(shop):
    """Trả về danh sách mã, tên, giá gốc và giá khuyến mãi."""

    result = []

    for ma, ten, gia_goc in shop.products:
        gia_khuyen_mai = eval_v2(shop.formula, gia_goc)

        result.append((ma, ten, gia_goc, gia_khuyen_mai))

    return result
def benchmark(sizes):
    """Đo thời gian thực hiện của hai giải pháp."""

    result = []

    for n in sizes:
        formula = "gia" + " 1 +" * n

        time_v1 = timeit.timeit(
            lambda: eval_v1(formula, 100),
            number=1
        ) * 1000

        time_v2 = timeit.timeit(
            lambda: eval_v2(formula, 100),
            number=1
        ) * 1000

        result.append((n, time_v1, time_v2))

    return result