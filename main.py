"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    for idx in range(len(books)):
        print(f"{idx + 1}. {format_book(books[idx])}")

    title_count, total_copies, total_value = stock_summary(books)
    print(f"Tổng: {title_count} đầu sách, {total_copies} cuốn, trị giá {money(total_value)}.")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    code = input("Mã sách: ")
    existing = find_book(books, code)

    if existing is not None:
        print(f"Mã đã có: {existing[1]} (tồn {existing[2]}).")
        qty_text = input("Số lượng nhập thêm: ")
        try:
            new_qty = add_stock(existing, qty_text)
        except ValueError as err:
            print(f"Lỗi: {err}")
            return
        print(f"Đã cộng thêm sách. Tồn mới: {new_qty}.")
        return

    clean_code = code.strip().upper()
    if clean_code == "":
        print("Lỗi: Mã sách không được để trống")
        return

    title = input("Tên sách: ")
    if title.strip() == "":
        print("Lỗi: Tên sách không được để trống")
        return

    price_text = input("Giá bán (đồng): ")
    qty_text = input("Số lượng nhập: ")
    try:
        add_book(books, clean_code, title, price_text, qty_text)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return
    print(f"Đã thêm sách mới {clean_code}. Kho có {len(books)} đầu sách.")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Mã sách: ")
    qty_text = input("Số lượng bán: ")
    try:
        updated = sell_book(books, code, qty_text)
    except ValueError as err:
        err_msg = str(err)
        if err_msg.startswith("Không đủ sách: còn "):
            print(f"Lỗi: {err_msg}, tồn giữ nguyên.")
        else:
            print(f"Lỗi: {err_msg}")
        return
    print(f"Đã bán sách. Còn lại: {updated[2]} cuốn.")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    top_list = top_stock(books, 3)
    print("Top 3 sách tồn nhiều nhất:")
    for idx in range(len(top_list)):
        print(f"{idx + 1}. {format_book(top_list[idx])}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_books(books)
        elif choice == "2":
            receive_menu(books)
        elif choice == "3":
            sell_menu(books)
        elif choice == "4":
            top_menu(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()