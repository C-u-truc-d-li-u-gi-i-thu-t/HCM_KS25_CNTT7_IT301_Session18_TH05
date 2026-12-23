"""Chương trình menu dòng lệnh bộ lọc sắp xếp Tiki."""
from bo_loc import ALLOWED, make_products, parse_criteria, sort_products, add_product


def show_menu():
    """In menu chính."""
    print()
    print("===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====")
    print("1. Xem sản phẩm (thứ tự đăng bán)")
    print("2. Sắp xếp theo tiêu chí")
    print("3. Đăng bán sản phẩm")
    print("4. Thoát")


def show_rows(rows):
    """In từng sản phẩm theo định dạng của bài."""
    for index, product in enumerate(rows, 1):
        code = product[0]
        name = product[1]
        price = product[2]
        rating = product[3]
        sold = product[4]

        print(
            f"{index}. {code} | {name} | {price}k | "
            f"{rating:.1f} sao | {sold} đã bán"
        )


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_rows(products)

        elif choice == "2":
            print("Tiêu chí: " + ", ".join(ALLOWED))
            raw_criteria = input(
                "Nhập tiêu chí, cách nhau bằng dấu phẩy: "
            )

            try:
                criteria = parse_criteria(raw_criteria)
                ordered_products = sort_products(products, criteria)
                print("Sắp xếp theo: " + " > ".join(criteria))
                show_rows(ordered_products)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            name = input("Tên sản phẩm: ")
            price_text = input("Giá (nghìn đồng): ")
            rating_text = input("Đánh giá (X.Y): ")
            sold_text = input("Số đã bán: ")

            try:
                code = add_product(
                    products,
                    name,
                    price_text,
                    rating_text,
                    sold_text,
                )
                print(f"Đã đăng bán {code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
