import sys
import timeit

OPENING = 2_000_000

_SAMPLE_BOOK = [
    ["GD001", "THU", 450_000],
    ["GD002", "CHI", 120_000],
    ["GD003", "THU", 980_000],
    ["GD004", "CHI", 300_000],
    ["GD005", "THU", 215_000],
    ["GD006", "CHI", 75_000],
]


def make_book():
    """Trả về bản sao độc lập của sáu giao dịch mẫu."""
    return [transaction.copy() for transaction in _SAMPLE_BOOK]


def make_big_book(n):
    """Tạo sổ giả lập n giao dịch để đo hiệu năng."""
    if type(n) is not int or n < 0:
        raise ValueError("n phải là số nguyên không âm")
    return [
        [f"GD{i + 1:06d}", "THU" if i % 2 == 0 else "CHI", 1]
        for i in range(n)
    ]


def balance_after_each(book):
    """Trả về số dư sau từng giao dịch bằng một lượt duyệt."""
    balance = OPENING
    balances = []
    for _, transaction_type, amount in book:
        if transaction_type == "THU":
            balance += amount
        else:
            balance -= amount
        balances.append(balance)
    return balances


def ending_balance(book):
    """Tính số dư cuối sổ trong một lượt duyệt."""
    balance = OPENING
    for _, transaction_type, amount in book:
        if transaction_type == "THU":
            balance += amount
        else:
            balance -= amount
    return balance


def add_tx(book, transaction_type, amount):
    if not isinstance(transaction_type, str) or transaction_type.upper() not in ("THU", "CHI"):
        raise ValueError("Lỗi: Loại giao dịch phải là THU hoặc CHI")
    transaction_type = transaction_type.upper()

    if type(amount) is not int or amount <= 0:
        raise ValueError("Lỗi: Số tiền phải là số nguyên dương")

    balance = ending_balance(book)
    if transaction_type == "CHI" and amount > balance:
        raise ValueError(
            f"Lỗi: Không đủ tiền trong quỹ: số dư {format_money(balance)}"
        )

    code = f"GD{len(book) + 1:03d}"
    book.append([code, transaction_type, amount])
    return code


def totals(book):

    income = 0
    expenses = 0
    for _, transaction_type, amount in book:
        if transaction_type == "THU":
            income += amount
        else:
            expenses += amount
    return income, expenses, OPENING + income - expenses


def top_expenses(book, limit=3):
    """Trả về tối đa limit khoản chi lớn nhất, giữ thứ tự sổ nếu hòa."""
    if type(limit) is not int or limit <= 0:
        raise ValueError("limit phải là số nguyên dương")
    expenses = [
        (index, transaction)
        for index, transaction in enumerate(book)
        if transaction[1] == "CHI"
    ]
    expenses.sort(key=lambda item: -item[1][2])
    return [transaction.copy() for _, transaction in expenses[:limit]]


def recent_transactions(book, k):
    """Trả về tối đa k giao dịch gần nhất, mới nhất trước."""
    if type(k) is not int or k <= 0:
        raise ValueError("Lỗi: Số giao dịch phải là số nguyên dương")
    return [transaction.copy() for transaction in reversed(book[-k:])]


def format_money(amount):
    """Định dạng số tiền theo dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def benchmark():
    """Đo thời gian tính số dư cuối và kích thước list sổ."""
    results = []
    previous_time = None
    for n in (20_000, 40_000, 80_000):
        book = make_big_book(n)
        elapsed = timeit.timeit(lambda: ending_balance(book), number=1) * 1000
        ratio = elapsed / previous_time if previous_time else None
        results.append((n, elapsed, sys.getsizeof(book), ratio))
        previous_time = elapsed
    return results
