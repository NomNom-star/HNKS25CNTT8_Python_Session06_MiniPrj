# khoi tao ton kho
laptop = 0
phone = 0
tablet = 0

while true:
    # menu
    print("\n===== quan ly kho =====")
    print("1. xem bao cao ton kho")
    print("2. nhap kho")
    print("3. xuat kho")
    print("4. canh bao ton kho thap")
    print("5. thoat")

    choice = input("chon chuc nang: ")

    # bao cao ton kho
    if choice == "1":
        print("\nlaptop:", laptop)
        print("phone:", phone)
        print("tablet:", tablet)

        print("\n--- bieu do ton kho ---")
        print("laptop (" + str(laptop) + "): ", end="")
        for i in range(laptop):
            print("*", end="")
        print()

        print("phone (" + str(phone) + "): ", end="")
        for i in range(phone):
            print("*", end="")
        print()

        print("tablet (" + str(tablet) + "): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()

    # nhap kho
    elif choice == "2":
        print("\n1. laptop")
        print("2. phone")
        print("3. tablet")

        product = input("chon san pham: ")

        while true:
            quantity = int(input("nhap so luong: "))
            if quantity < 0:
                print("so luong khong hop le, vui long nhap lai!")
                continue
            break

        if product == "1":
            laptop += quantity
        elif product == "2":
            phone += quantity
        elif product == "3":
            tablet += quantity
        else:
            print("san pham khong hop le")

    # xuat kho
    elif choice == "3":
        print("\n1. laptop")
        print("2. phone")
        print("3. tablet")

        product = input("chon san pham: ")

        while true:
            quantity = int(input("nhap so luong: "))
            if quantity < 0:
                print("so luong khong hop le, vui long nhap lai!")
                continue
            break

        if product == "1":
            if quantity > laptop:
                print("khong du hang")
            else:
                laptop -= quantity

        elif product == "2":
            if quantity > phone:
                print("khong du hang")
            else:
                phone -= quantity

        elif product == "3":
            if quantity > tablet:
                print("khong du hang")
            else:
                tablet -= quantity

        else:
            print("san pham khong hop le")

    # canh bao ton kho thap
    elif choice == "4":
        if laptop < 10:
            print("[canh bao] laptop sap het (chi con", laptop, "san pham)")

        if phone < 10:
            print("[canh bao] phone sap het (chi con", phone, "san pham)")

        if tablet < 10:
            print("[canh bao] tablet sap het (chi con", tablet, "san pham)")

    # thoat
    elif choice == "5":
        print("thoat chuong trinh")
        break

    # lua chon khong hop le
    else:
        print("lua chon khong hop le")