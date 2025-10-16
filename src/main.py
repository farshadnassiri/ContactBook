class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phonenumber, email, address):
        if name not in self.contacts:
            self.contacts[name] = {"phone": phonenumber, "email": email, "address": address}
            print("Contact added successfully!")
        else:
            print("Contact already exists!")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        for name, info in sorted(self.contacts.items()):
            print("Name:", name)
            print("Phone:", info["phone"])
            print("Email:", info["email"])
            print("Address:", info["address"])
            print("-----------------------")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    def edit_contact(self, name, phone=None, email=None, address=None):
        if name in self.contacts:
            if phone:
                self.contacts[name]["phone"] = phone
            if email:
                self.contacts[name]["email"] = email
            if address:
                self.contacts[name]["address"] = address
            print("Contact updated successfully!")
        else:
            print("Contact not found!")

if __name__ == "__main__":
    book = ContactBook()

    while True:
        print("\n--- Contact Book Application ---")
        print("1. Add contact")
        print("2. Edit contact")
        print("3. View contacts")
        print("4. Delete contact")
        print("5. Quit")

        try:
            user_choice = input("\nPlease choose an option: ").strip()
            print(f"[DEBUG] user_choice = '{user_choice}'")  # برای تست و اشکال‌زدایی

            if user_choice == "1":
                name = input("\nEnter Contact name: ")
                phone = input("Enter Contact phone: ")
                email = input("Enter Contact email: ")
                address = input("Enter Contact address: ")
                book.add_contact(name, phone, email, address)

            elif user_choice == "2":
                name = input("\nEnter name of the contact to edit: ")
                phone = input("Enter new phone number or press Enter to keep unchanged: ")
                email = input("Enter new email or press Enter to keep unchanged: ")
                address = input("Enter new address or press Enter to keep unchanged: ")
                book.edit_contact(name, phone or None, email or None, address or None)

            elif user_choice == "3":
                print("\nList of Contacts:")
                book.view_contacts()

            elif user_choice == "4":
                name = input("\nEnter name of contact to delete: ")
                book.delete_contact(name)

            elif user_choice == "5":
                print("\nThank You for using Contact Book Application. Goodbye!")
                break

            else:
                print("\nInvalid choice! Please try again.")

        except Exception as e:
            print(f"\n⚠️ Error occurred: {e}")
