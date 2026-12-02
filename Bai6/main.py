
from so_quy import (
    add_tx,
    balance_after_each,
    benchmark,
    ending_balance,
    format_money,
    make_book,
    recent_transactions,
    top_expenses,
    totals,
)


def print_main_menu():
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def show_book(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        balances = balance_after_each(book)
        for transaction, balance in zip(book, balances):
            code, transaction_type, amount = transaction
            print(
                f"{code} | {transaction_type} | {format_money(amount)}"
                f" | số dư {format_money(balance)}"
            )
    elif choice == "2":
        try:
            k = int(input("Số giao dịch: ").strip())
            for code, transaction_type, amount in recent_transactions(book, k):
                print(f"{code} | {transaction_type} | {format_money(amount)}")
        except ValueError as error:
            print(str(error))
    else:
        print("Lựa chọn không hợp lệ.")


def show_report(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        income, expenses, balance = totals(book)
        print(
            f"Tổng thu: {format_money(income)} | "
            f"Tổng chi: {format_money(expenses)} | "
            f"Số dư: {format_money(balance)}"
        )
    elif choice == "2":
        expenses = top_expenses(book)
        if not expenses:
            print("Chưa có khoản chi nào.")
        else:
            for code, transaction_type, amount in expenses:
                print(f"{code} | {transaction_type} | {format_money(amount)}")
    else:
        print("Lựa chọn không hợp lệ.")


def show_benchmark():
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    for n, elapsed, size, ratio in benchmark():
        ratio_text = "" if ratio is None else f" (x{ratio:.1f})"
        print(f"{n} | {elapsed:.2f}{ratio_text} | {size}")


def run():
    book = make_book()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_book(book)
        elif choice == "2":
            transaction_type = input("Loại (THU/CHI): ")
            raw_amount = input("Số tiền (đồng): ").strip()
            try:
                amount = int(raw_amount)
            except ValueError:
                print("Lỗi: Số tiền phải là số nguyên dương")
                continue
            try:
                code = add_tx(book, transaction_type, amount)
                print(f"Đã ghi {code}. Số dư: {format_money(ending_balance(book))}")
            except ValueError as error:
                print(str(error))
        elif choice == "3":
            show_report(book)
        elif choice == "4":
            show_benchmark()
        elif choice == "5":
            print(
                f"Chốt ca với số dư {format_money(ending_balance(book))}. "
                "Tạm biệt!"
            )
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()
