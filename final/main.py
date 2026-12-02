import menu
import datetime
import ast


def order(phone):
    order = []
    timestamp = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    menu_items = menu.read_menu()
    order.append(phone)

    if not menu_items:
        print("Unable to place an order because the menu could not be loaded.")
        return order

    sizes, cheeses, condiments, toppings, drinks, drink_size = (
        menu.split_into_variables(menu_items)
    )
    while True:

        my_length = menu.print_sizes(sizes)
        try:
            size = int(input("please enter the number of what size you would like:  "))
            size = size.strip()
            if size < 1 or size > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:

                sizes = sizes.split(",")
                # left off here
                order.append(sizes[size - 1])

                break
        except ValueError:
            print(f"enter number between 1 and {size -1}")
            continue

    while True:
        my_length = menu.print_cheeses(cheeses)
        try:
            cheese = int(
                input(
                    "please enter the number of what kind of cheese you would like:  "
                )
            )
            if cheese < 1 or cheese > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:
                order.append(cheeses.split(",")[cheese - 1].strip())
                break
        except ValueError:
            print(f"enter number between 1 and {my_length}")
            continue
    while True:
        my_length = menu.print_condiments(condiments)
        try:
            condiment = int(
                input("please enter the number of what condiment you would like:  ")
            )
            # todo allow more than one
            if condiment < 1 or condiment > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:
                order.append(condiments.split(",")[condiment - 1].strip())
                break
        except ValueError:
            print(f"enter number between 1 and {my_length}")
            continue

    while True:
        my_length = menu.print_toppings(toppings)
        try:
            topping = int(
                input("please enter the number of what topping you would like:  ")
            )
            # todo allow more than one
            if topping < 1 or topping > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:
                order.append(toppings.split(",")[topping - 1].strip())
                break
        except ValueError:
            print(f"enter number between 1 and {my_length}")
            continue

    while True:
        my_length = menu.print_drinks(drinks)
        try:
            drink = int(
                input("please enter the number of what drink you would like:  ")
            )
            if drink < 1 or drink > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:
                order.append(drinks.split(",")[drink - 1].strip())
                break
        except ValueError:
            print(f"enter number between 1 and {my_length}")
            continue

    while True:
        my_length = menu.print_drink_size(drink_size)
        try:
            drink = int(
                input("please enter the number of what drink size you would like:  ")
            )
            if drink < 1 or drink > my_length:
                print(f"enter number between 1 and {my_length}")
                continue
            else:
                order.append(drink_size.split(",")[drink - 1].strip())
                break
        except ValueError:
            print(f"enter number between 1 and {my_length}")
            continue

    with open("Python_2026\\final\\orders.txt", "a") as file:
        file.write(f"{timestamp}*{order}\n")
    order = f"{timestamp}*{order}"
    return order


def login():
    # get user information
    # check if customer already exists
    phone = input("please enter your phone number:   ")
    name = input("please enter your name:  ")
    with open("customer_list.txt", "a") as f:
        f.write(f"{phone}\n")
        f.write(f"{name}\n")
    return phone, name


def confirm_order(order):
    correct = display_order(order)
    timestamp = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    print(correct)
    with open("Python_2026\\final\\reciept.txt", "w") as file:
        file.write(f"{timestamp}*{correct}\n")


def display_order(order_record):
    my_order = order_record.split("*")

    stamp = str(my_order[0].strip())
    all_orders = []
    order_items = {}
    count = 0
    try:
        with open("Python_2026\\final\\orders.txt", "r") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue
                all_orders.append(line)
                category, separator, detail = line.partition("*")

                category = str(category.strip())
                if category == stamp:
                    detail = detail.strip()

                    order_items[category] = detail
                    items = ast.literal_eval(detail)
                    for item in items:
                        print(item)
                else:
                    continue

            correct = input(
                "would you like to continue with this order as is(y/n)"
            ).upper()
            if correct == "Y":
                print("your order will be ready in 20 minutes")

                return order_items

            else:
                while True:
                    correct = input(
                        "would you like to \n1.  change \nor \n2.  cancel?  \nenter 1 or 2:  "
                    )

                    if correct == "1":

                        phone = ast.literal_eval(order_items[stamp])

                        my_phone = phone[0]
                        all_orders.pop()
                        with open("Python_2026\\final\\orders.txt", "w") as file:
                            for saved_line in all_orders:
                                file.write(saved_line)
                        order_items = order(my_phone)
                        print("your order has been updated")
                        return order_items
                    elif correct == "2":
                        all_orders.pop()
                        with open("Python_2026\\final\\orders.txt", "w") as file:
                            for saved_line in all_orders:
                                file.write(saved_line)
                        return "order was canceled"
                    else:
                        print(
                            "Please enter 1 if you want to change your order. Or enter 2 if you want to delete it."
                        )
                        continue
    except FileNotFoundError:
        print("File not found. Please create an order.")
        return order_items

    except Exception as e:
        print(e)
        return order_items


def main():
    phone, name = login()
    my_order = order(phone)
    confirm_order(my_order)


if __name__ == "__main__":
    main()
