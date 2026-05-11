customer_count = 0

while True:

    customer_count = customer_count + 1

    total_bill = 0
    total_items = 0

    print("\n================================================")
    print("        SWASTIK SWEET SHOP")
    print("================================================")

    name = input("\nEnter Customer Name : ")

    while True:

        print("\n------------------- MENU -------------------")

        print("1.  Kaju Katli        - ₹500")
        print("2.  Rasgulla          - ₹300")
        print("3.  Rasmalai          - ₹400")

        print("4.  Motichur Laddu    - ₹250")
        print("5.  Besan Laddu       - ₹220")
        print("6.  Suji Laddu        - ₹200")

        print("7.  Milk Cake         - ₹450")
        print("8.  Shahi Tukda       - ₹350")

        print("9.  Samosa            - ₹20")
        print("10. Chips             - ₹30")
        print("11. Coke              - ₹40")

        print("12. Exit")

        choice = int(input("\nEnter Your Choice : "))

        match choice:

            case 1:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 500 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Kaju Katli Added")
                print("Price = ₹", price)

            case 2:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 300 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Rasgulla Added")
                print("Price = ₹", price)

            case 3:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 400 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Rasmalai Added")
                print("Price = ₹", price)

            case 4:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 250 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Motichur Laddu Added")
                print("Price = ₹", price)

            case 5:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 220 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Besan Laddu Added")
                print("Price = ₹", price)

            case 6:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 200 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Suji Laddu Added")
                print("Price = ₹", price)

            case 7:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 450 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Milk Cake Added")
                print("Price = ₹", price)

            case 8:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 350 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Shahi Tukda Added")
                print("Price = ₹", price)

            case 9:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 20 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Samosa Added")
                print("Price = ₹", price)

            case 10:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 30 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Chips Added")
                print("Price = ₹", price)

            case 11:

                qty = int(input("Enter Quantity : "))

                if qty <= 0:
                    print("Invalid Quantity")
                    continue

                price = 40 * qty

                total_bill = total_bill + price

                total_items = total_items + qty

                print("Coke Added")
                print("Price = ₹", price)

            case 12:
                break

            case _:
                print("Invalid Choice")
                continue

        more = input("\nDo You Want More Items? (yes/no) : ")

        if more.lower() == "no":
            break

    gst = total_bill * 5 / 100

    if total_bill > 1000:

        discount = total_bill * 10 / 100

    else:

        discount = 0

    final_bill = total_bill + gst - discount

    print("\n================================================")
    print("                 FINAL BILL")
    print("================================================")

    print("Customer Name         :", name)

    print("Total Items Purchased :", total_items)

    print("Subtotal              : ₹", total_bill)

    print("GST 5%                : ₹", gst)

    print("Discount              : ₹", discount)

    print("------------------------------------------------")

    print("Final Bill            : ₹", final_bill)

    print("------------------------------------------------")

    print("\nPayment Method")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")

    payment = int(input("Choose Payment Method : "))

    match payment:

        case 1:
            print("Payment Successful Through Cash")

        case 2:
            print("Payment Successful Through UPI")

        case 3:
            print("Payment Successful Through Card")

        case _:
            print("Invalid Payment Method")

    print("\nThank You For Visiting Swastik Sweet & Snacks Shop")

    print("Total Customers Visited =", customer_count)

    next_customer = input("\nNext Customer? (yes/no) : ")

    if next_customer.lower() == "no":

        print("\nShop Closed")

        break