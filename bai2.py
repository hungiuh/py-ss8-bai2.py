product_description = ""
discount_codes = ""

while True:

    print("""
=+= HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE =+=

1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
5. Thoát chương trình
""")

    menu_choice = input(
        "Mời bạn chọn chức năng (1-5): "
    )

    if not menu_choice.isdigit():

        print("""
[LỖI] Lựa chọn không hợp lệ
""")

        continue

    menu_choice = int(menu_choice)

    match menu_choice:

        case 1:

            shop_name = input(
                "Nhập tên shop: "
            )

            product_name = input(
                "Nhập tên sản phẩm: "
            )

            product_description_input = input(
                "Nhập mô tả sản phẩm: "
            )

            category_name = input(
                "Nhập danh mục sản phẩm: "
            )

            keyword_input = input(
                "Nhập danh sách từ khóa: "
            )

            if not shop_name.strip():

                print("""
Tên shop không được bỏ trống
""")

                continue

            if not product_description_input.strip():

                print("""
Mô tả sản phẩm không được rỗng
""")

                continue

            normalized_shop_name = (
                shop_name.strip()
            )

            normalized_product_name = (
                product_name.strip().title()
            )

            normalized_description = (
                product_description_input.strip()
            )

            normalized_category = (
                category_name.strip().lower()
            )

            normalized_keywords = (
                keyword_input.replace(" ", "")
            )

            keyword_count = (
                normalized_keywords.count(",")
                + 1
            )

            description_length = len(
                normalized_description
            )

            lowercase_description = (
                normalized_description.lower()
            )

            uppercase_description = (
                normalized_description.upper()
            )

            product_description = (
                normalized_description
            )

            print("""
===== BÁO CÁO THỐNG KÊ =====
""")

            print(
                "Tên shop:",
                normalized_shop_name
            )

            print(
                "Tên sản phẩm:",
                normalized_product_name
            )

            print(
                "Mô tả sản phẩm:",
                normalized_description
            )

            print(
                "Độ dài mô tả:",
                description_length
            )

            print(
                "Danh mục sản phẩm:",
                normalized_category
            )

            print(
                "Danh sách từ khóa:",
                normalized_keywords
            )

            print(
                "Số lượng từ khóa:",
                keyword_count
            )

            print(
                "Mô tả chữ thường:",
                lowercase_description
            )

            print(
                "Mô tả chữ hoa:",
                uppercase_description
            )

        case 2:

            raw_shop_name = input(
                "Nhập tên shop: "
            )

            if not raw_shop_name.strip():

                print("""
Tên shop không được bỏ trống
""")

                continue

            normalized_shop = (
                raw_shop_name
                .strip()
                .lower()
                .replace(" ", "-")
            )

            if not normalized_shop.startswith(
                "shop-"
            ):

                normalized_shop = (
                    "shop-"
                    + normalized_shop
                )

            print(
                "Tên shop ban đầu:",
                raw_shop_name
            )

            print(
                "Tên shop chuẩn hóa:",
                normalized_shop
            )

        case 3:

            discount_code = input(
                "Nhập mã giảm giá: "
            )

            if not discount_code:

                print("""
Mã giảm giá không được rỗng
""")

            elif " " in discount_code:

                print("""
Mã giảm giá không được chứa khoảng trắng
""")

            elif (
                len(discount_code) < 6
                or len(discount_code) > 12
            ):

                print("""
Mã giảm giá phải có độ dài từ 6 đến 12 ký tự
""")

            elif not discount_code.isupper():

                print("""
Mã giảm giá phải viết hoa toàn bộ
""")

            elif not discount_code.isalnum():

                print("""
Mã giảm giá chỉ được chứa chữ cái và chữ số
""")

            elif not discount_code.startswith(
                "SALE"
            ):

                print("""
Mã giảm giá phải bắt đầu bằng SALE
""")

            else:

                print("""
Mã giảm giá hợp lệ
""")

                if discount_codes == "":

                    discount_codes = (
                        discount_code
                    )

                else:

                    discount_codes = (
                        discount_codes
                        + ", "
                        + discount_code
                    )

                print("""
Danh sách mã giảm giá:
""")

                print(
                    discount_codes
                )

        case 4:

            if not product_description:

                print("""
Chưa có mô tả sản phẩm
""")

                continue

            old_keyword = input(
                "Nhập từ khóa cần tìm: "
            )

            new_keyword = input(
                "Nhập từ khóa thay thế: "
            )

            if old_keyword in product_description:

                keyword_count = (
                    product_description.count(
                        old_keyword
                    )
                )

                updated_description = (
                    product_description.replace(
                        old_keyword,
                        new_keyword
                    )
                )

                print(
                    "Số lần xuất hiện:",
                    keyword_count
                )

                print("""
Mô tả sau khi thay thế:
""")

                print(
                    updated_description
                )

            else:

                print("""
Không tìm thấy từ khóa
""")

        case 5:

            print("""
Thoát chương trình
""")

            break

        case _:

            print("""
[LỖI] Vui lòng chọn từ 1 đến 5
""")