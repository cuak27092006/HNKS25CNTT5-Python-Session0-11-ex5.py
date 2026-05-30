product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG YODY =====")
    print("1. Hiển thị sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Đổi trả")
    print("4. Giảm giá")
    print("5. Nhập hàng")
    print("6. Thoát")

    choice = input("Chọn: ")

    match choice:

        case "1":
            if len(product_list) == 0:
                print("Danh sách trống")
            else:
                for i in range(len(product_list)):
                    p = product_list[i]

                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(i + 1, "|", p["product_id"], "|", p["product_name"], "| Giá:", p["price"], "| Tồn:", p["quantity"], "| Đã bán:", p["sold"], "| Trả:", p["returned"], "| Giảm:", str(p["discount"]) + "%", "|", status)

        case "2":
            pid = input("Nhập mã: ").strip().upper()
            qty = input("Nhập số lượng: ")

            if not qty.isdigit() or int(qty) <= 0:
                print("Số lượng không hợp lệ")
                continue

            qty = int(qty)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    found = True

                    if qty > p["quantity"]:
                        print("Không đủ hàng")
                    else:
                        price = p["price"] * (100 - p["discount"]) / 100
                        total = price * qty

                        p["quantity"] -= qty
                        p["sold"] += qty

                        print("Thanh toán:", int(total))
                    break

            if not found:
                print("Không tìm thấy sản phẩm")

        case "3":
            pid = input("Nhập mã: ").strip().upper()
            qty = input("Nhập số lượng trả: ")

            if not qty.isdigit() or int(qty) <= 0:
                print("Số lượng không hợp lệ")
                continue

            qty = int(qty)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    found = True

                    if qty > p["sold"]:
                        print("Vượt số lượng đã bán")
                    else:
                        price = p["price"] * (100 - p["discount"]) / 100
                        refund = price * qty

                        p["sold"] -= qty
                        p["quantity"] += qty
                        p["returned"] += qty

                        print("Hoàn tiền:", int(refund))
                    break

            if not found:
                print("Không tìm thấy sản phẩm")

        case "4":
            pid = input("Nhập mã: ").strip().upper()
            dis = input("Nhập % giảm: ")

            if not dis.isdigit() or int(dis) < 0 or int(dis) > 70:
                print("Giảm giá không hợp lệ")
                continue

            dis = int(dis)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    p["discount"] = dis
                    found = True
                    print("Đã cập nhật giảm giá")
                    break

            if not found:
                print("Không tìm thấy sản phẩm")

        case "5":
            pid = input("Nhập mã: ").strip().upper()
            qty = input("Nhập số lượng: ")

            if not qty.isdigit() or int(qty) <= 0:
                print("Số lượng không hợp lệ")
                continue

            qty = int(qty)
            found = False

            for p in product_list:
                if p["product_id"] == pid:
                    p["quantity"] += qty
                    found = True
                    print("Đã nhập hàng")
                    break

            if not found:
                print("Không tìm thấy sản phẩm")

        case "6":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")