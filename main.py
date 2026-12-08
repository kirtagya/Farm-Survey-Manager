
import csv
import os

FILE_PATH = "data/farmers.csv"

def total_farmers():
    print("Total farmers: 11")


def farmer():
    print("farmers")    

def add_farmer():
    name = input("Enter farmer name: ")
    phone = input("Enter phone number: ")
    area = input("Enter farm area (hectares): ")

    file_exists = os.path.exists(FILE_PATH)

    with open(FILE_PATH, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Phone", "Area"])

        writer.writerow([name, phone, area])

    print("Farmer added successfully!")


def view_farmers():
    if not os.path.exists(FILE_PATH):
        print("No farmer records found.")
        return

    with open(FILE_PATH, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)


def main():
    while True:
        print("\n--- Farm Survey Manager ---")
        print("1. Add Farmer")
        print("2. View Farmers")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_farmer()
        elif choice == "2":
            view_farmers()
        elif choice == "3":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
