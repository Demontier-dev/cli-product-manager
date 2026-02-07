products = []

def show_menu():
    print("\n=== PRODUCT MANAGER ===")
    print("1 - Add product")
    print("2 - List products")
    print("3 - Exit")

def read_price():
    while True:
        raw = input("Product price: ").strip().replace(",", ".")
        try:
            price = float(raw)
            if price < 0:
                print("Price must be >= 0.")
                continue
            return price
        except ValueError:
            print("Invalid price. Type a number (e.g., 10.50 or 10,50).")

def add_product():
    name = input("Product name: ").strip().lower()
    if not name:
        print("Invalid name.")
        return

    price = read_price()
    products.append({"name": name, "price": price})
    print("Product added successfully.")

def list_products():
    if not products:
        print("No products registered.")
        return

    print("\n--- PRODUCTS ---")
    for p in products:
        print(f'{p["name"]} - $ {p["price"]:.2f}')

def main():
    while True:
        show_menu()
        option = input("Choose an option: ").strip()

        if option == "1":
            add_product()
        elif option == "2":
            list_products()
        elif option == "3":
            print("Exiting application...")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
