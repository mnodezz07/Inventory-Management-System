import requests
BASE_URL = "http://127.0.0.1:5000/api"

# Adding Inventory Item
def add_inventory():
    print("\n--- ADD INVENTORY ITEM ---")

    name = input("Product name: ").strip()
    barcode = input("Product barcode: ").strip()

    if not name:
        print("Product name is required.")
        return

    try:
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))

        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative.")
            return

    except ValueError:
        print("Invalid input. Enter numeric values.")
        return

    data = {
        "name": name,
        "barcode": barcode or None,
        "quantity": quantity,
        "price": price
    }

    try:
        response = requests.post(
            f"{BASE_URL}/inventory",
            json=data,
            timeout=10
        )

        if response.status_code == 201:
            print("\nProduct added successfully!")
            print(response.json())

        else:
            print("Failed to add product:", response.text)

    except requests.RequestException as error:
        print("Connection error:", error)

# Viewing All Inventory

# Viewing All Inventory
def view_inventory():

    print("\n--- INVENTORY LIST ---")

    try:
        response = requests.get(
            f"{BASE_URL}/inventory",
            timeout=10
        )

        response.raise_for_status()

        data = response.json()
        items = data.get("items", [])

        if not items:
            print("No inventory items found.")
            return

        for item in items:
            print("-" * 40)
            print(f"ID: {item['id']}")
            print(f"Name: {item['name']}")
            print(f"Category: {item.get('category') or 'N/A'}")
            print(f"Quantity: {item['quantity']}")
            print(f"Price: KSh {item['price']:,.2f}")
            print(f"Description: {item.get('description') or 'N/A'}")

    except requests.RequestException as error:
        print("Unable to retrieve inventory:", error)



# Viewing a Single Inventory Item
def view_inventory_item():

    print("\n--- VIEW SINGLE INVENTORY ITEM ---")

    try:
        item_id = int(input("Enter inventory item ID: "))

        response = requests.get(
            f"{BASE_URL}/inventory/{item_id}",
            timeout=10
        )

        if response.status_code == 404:
            print("Inventory item not found.")
            return

        response.raise_for_status()

        data = response.json()

        # Handle either a direct item or an item wrapped in a response
        item = data.get("item", data)

        print("\n--- INVENTORY ITEM DETAILS ---")
        print(f"ID: {item['id']}")
        print(f"Name: {item['name']}")
        print(f"Barcode: {item.get('barcode') or 'N/A'}")
        print(f"Category: {item.get('category') or 'N/A'}")
        print(f"Quantity: {item['quantity']}")
        print(f"Price: KSh {item['price']:,.2f}")
        print(f"Description: {item.get('description') or 'N/A'}")

    except ValueError:
        print("Please enter a valid numeric item ID.")

    except requests.RequestException as error:
        print("Unable to retrieve inventory item:", error)




# Updating Inventory
def update_inventory():

    print("\n--- UPDATE INVENTORY ---")

    try:
        item_id = int(input("Enter product ID: "))

        print("\n1. Update Price")
        print("2. Update Quantity")

        choice = input("Select option: ")

        if choice == "1":

            price = float(input("Enter new price: "))

            if price < 0:
                print("Price cannot be negative.")
                return

            data = {"price": price}

        elif choice == "2":

            quantity = int(input("Enter new quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
                return

            data = {"quantity": quantity}

        else:
            print("Invalid option.")
            return

        response = requests.patch(
            f"{BASE_URL}/inventory/{item_id}",
            json=data,
            timeout=10
        )

        if response.status_code == 200:
            print("Inventory updated successfully!")
            print(response.json())

        elif response.status_code == 404:
            print("Product not found.")

        else:
            print("Update failed:", response.text)

    except ValueError:
        print("Invalid input. Please enter numeric values.")

    except requests.RequestException as error:
        print("API connection error:", error)


# Deleting Inventory
def delete_inventory():

    print("\n--- DELETE INVENTORY ITEM ---")

    try:
        item_id = int(input("Enter product ID: "))

        confirm = input(
            "Confirm deletion? (y/n): "
        ).lower()

        if confirm != "y":
            print("Deletion cancelled.")
            return

        response = requests.delete(
            f"{BASE_URL}/inventory/{item_id}",
            timeout=10
        )

        if response.status_code == 200:
            print("Product deleted successfully!")

        elif response.status_code == 404:
            print("Product not found.")

        else:
            print("Deletion failed:", response.text)

    except ValueError:
        print("Please enter a valid product ID.")

    except requests.RequestException as error:
        print("API connection error:", error)


# Finding Product on OpenFoodFacts
def find_product():

    print("\n--- OPENFOODFACTS SEARCH ---")

    print("1. Search by Barcode")
    print("2. Search by Product Name")

    choice = input("Select option: ")

    try:

        if choice == "1":

            barcode = input("Enter barcode: ").strip()

            if not barcode:
                print("Barcode is required.")
                return

            response = requests.get(
                f"{BASE_URL}/inventory/search/barcode/{barcode}",
                timeout=15
            )

            if response.status_code == 200:
                print("\nProduct found!")
                print(response.json())

            elif response.status_code == 404:
                print("Product not found.")

            else:
                print("API error:", response.text)

        elif choice == "2":

            name = input("Enter product name: ").strip()

            if not name:
                print("Product name is required.")
                return

            response = requests.get(
                f"{BASE_URL}/inventory/search/name",
                params={"name": name},
                timeout=15
            )

            if response.status_code == 200:

                products = response.json().get("results", [])

                if not products:
                    print("No products found.")
                    return

                for index, product in enumerate(products, start=1):

                    print(f"\nProduct {index}")
                    print(f"Name: {product.get('name')}")
                    print(f"Brand: {product.get('brand')}")
                    print(f"Barcode: {product.get('barcode')}")
                    print(f"Category: {product.get('category')}")

            else:
                print("Search failed:", response.text)

        else:
            print("Invalid selection.")

    except requests.RequestException as error:
        print("OpenFoodFacts search failed:", error)

# Main Menu
def main():

    while True:

        print("\n")
        print("=" * 45)
        print("     INVENTORY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add inventory item")
        print("2. View all inventory")
        print("3. View single item")
        print("4. Update inventory")
        print("5. Delete inventory item")
        print("6. Find product on OpenFoodFacts")
        print("7. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_inventory()

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            view_inventory_item()

        elif choice == "4":
            update_inventory()

        elif choice == "5":
            delete_inventory()

        elif choice == "6":
            find_product()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()


