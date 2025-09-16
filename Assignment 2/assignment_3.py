from datetime import datetime


# here we make  BASE CLASS for listing
class Listing:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Price must be a non-negative number.")
        self._price = float(value)

    def __str__(self):
        return f"Item: {self.name}\nPrice: € {self.price:,.2f}"


# ================= SUBCLASSES =================
class HouseListing(Listing):
    def __init__(self, address: str, price: float, bedrooms: int, bathrooms: int, area: float):
        super().__init__(address, price)
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms
        self.area = area

    def __str__(self):
        return (f"🏠 House: {self.name}\n"
                f"Price: € {self.price:,.2f}\n"
                f"Bedrooms: {self.bedrooms}, Bathrooms: {self.bathrooms}\n"
                f"Area: {self.area:.0f} m²")


class FurnitureListing(Listing):
    def __init__(self, name: str, price: float, material: str, condition: str):
        super().__init__(name, price)
        self.material = material
        self.condition = condition

    def __str__(self):
        return (f"🪑 Furniture: {self.name}\n"
                f"Price: € {self.price:,.2f}\n"
                f"Material: {self.material}, Condition: {self.condition}")


class PerishableListing(Listing):
    def __init__(self, name: str, price: float, expiration_date: str, storage: str):
        super().__init__(name, price)
        try:
            self.expiration_date = datetime.strptime(expiration_date, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Expiration date must be in YYYY-MM-DD format.")
        self.storage = storage

    def __str__(self):
        return (f"🥦 Perishable: {self.name}\n"
                f"Price: € {self.price:,.2f}\n"
                f"Expires: {self.expiration_date}, Storage: {self.storage}")


# here i am going to do  MANAGER CLASSES for listimg
class ListingManager:
    def __init__(self):
        self.listings = []

    def add_listing(self, listing: Listing):
        self.listings.append(listing)

    def remove_listing(self, index: int):
        if 0 <= index < len(self.listings):
            return self.listings.pop(index)
        return None

    def get_listing(self, index: int):
        if 0 <= index < len(self.listings):
            return self.listings[index]
        return None

    def get_all_listings(self):
        return self.listings


class PropertyManager:
    def __init__(self, manager):
        self.manager = manager

    def run(self):
        while True:
            print("\n--- Multi-Listing System ---")
            print("1. Print all listings")
            print("2. View listing details")
            print("3. Purchase a listing")
            print("4. Create a new listing")
            print("5. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                self.print_all_listings()
            elif choice == "2":
                self.print_listing_info()
            elif choice == "3":
                self.purchase_listing()
            elif choice == "4":
                self.create_listing()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, try again.")

    def print_all_listings(self):
        listings = self.manager.get_all_listings()
        if not listings:
            print("No listings available.")
            return
        for i, listing in enumerate(listings):
            print(f"[{i}] {listing.name} - €{listing.price:,.2f}")
        input("Press Enter to continue...")

    def print_listing_info(self):
        index = input("Enter the listing index: ")
        if not index.isdigit():
            print("Invalid input.")
            return
        listing = self.manager.get_listing(int(index))
        if listing:
            print("\n" + str(listing))
        else:
            print("Listing not found.")
        input("Press Enter to continue...")

    def purchase_listing(self):
        index = input("Enter index of listing to purchase: ")
        if not index.isdigit():
            print("Invalid input.")
            return
        purchased = self.manager.remove_listing(int(index))
        if purchased:
            print(f"You bought: {purchased.name} for €{purchased.price:,.2f}")
        else:
            print("Listing not found.")

    def create_listing(self):
        print("\nChoose listing type:")
        print("1. House")
        print("2. Furniture")
        print("3. Perishable")
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                address = input("Address: ")
                price = float(input("Price: "))
                bedrooms = int(input("Bedrooms: "))
                bathrooms = int(input("Bathrooms: "))
                area = float(input("Area (m²): "))
                new_listing = HouseListing(address, price, bedrooms, bathrooms, area)

            elif choice == "2":
                name = input("Furniture name: ")
                price = float(input("Price: "))
                material = input("Material: ")
                condition = input("Condition (new/used): ")
                new_listing = FurnitureListing(name, price, material, condition)

            elif choice == "3":
                name = input("Perishable name: ")
                price = float(input("Price: "))
                expiration_date = input("Expiration date (YYYY-MM-DD): ")
                storage = input("Storage requirement (e.g. refrigerated): ")
                new_listing = PerishableListing(name, price, expiration_date, storage)

            else:
                print("Invalid choice.")
                return

            self.manager.add_listing(new_listing)
            print("Listing created successfully.")

        except ValueError as e:
            print(f"Error: {e}")


# here is my SAMPLE DATA 
def get_sample_listings():
    return [
        HouseListing("Viljelijäntie 4-6 E", 220000.0, 3, 2, 150),
        HouseListing("Kennelmaki 2B", 330000.0, 4, 3, 250),
        FurnitureListing("Wooden Dining Table", 500.0, "Oak Wood", "Used"),
        FurnitureListing("Office Chair", 150.0, "Leather", "New"),
        PerishableListing("Milk", 2.5, "2025-09-20", "Refrigerated"),
        PerishableListing("Apples", 4.0, "2025-09-25", "Room Temperature")
    ]


# ================= MAIN PROGRAM =================
def main():
    manager = ListingManager()
    for listing in get_sample_listings():
        manager.add_listing(listing)

    property_manager = PropertyManager(manager)
    property_manager.run()


if __name__ == "__main__":
    main()
