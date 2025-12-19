from supermarket_classes import UserManager, Product, Cart

manager = UserManager()

catalog = [
    Product(1, "Soda", 1),
    Product(2, "Chips", 2),
    Product(3, "Chocolate", 3),
    Product(4,  "Cookies", 4),
    Product(5, "Candy", 5),
    Product(6, "Gum", 6)
]

while True:
    print("\n--- SUPERMARKET MENU ---")
    print("1. Register\n2. Login\n3. Exit")
    option = input("Select: ")

    if option == "1":
        fn = input("First Name: ")
        ln = input("Last Name: ")
        em = input("Email: ")
        ps = input("Password: ")
        manager.register(fn, ln, em, ps)

    elif option == "2":
        em = input("Email: ")
        ps = input("Password: ")
        current_user = manager.login(em, ps)

        if current_user:
            print(f"Welcome, {current_user.first_name}!")
            user_cart = Cart() 
            
            while True:
                print("\n--- STORE MENU ---")
                print("1. View List\n2. Add Product\n3. View Cart\n4. Clear Cart\n5. Logout")
                store_op = input("Choice: ")

                if store_op == "1":
                    for p in catalog: print(p)
                elif store_op == "2":
                    p_id = int(input("Enter Product ID: "))
                    for p in catalog:
                        if p.id == p_id:
                            user_cart.add_to_cart(p)
                elif store_op == "3":
                    user_cart.show_cart()
                elif store_op == "4":
                    user_cart.items = []
                    print("Cart cleared.")
                elif store_op == "5":
                    break
        else:
            print("Login failed. Try again.")

    elif option == "3":
        print("System closed.")
        break