import csv
import os

FILE_NAME = "house_price_dataset.csv"

# Default sample data
sample_data = [
    {"ID": "1", "House_Name": "GreenVilla", "Price": "750000", "Location": "Chennai"},
    {"ID": "2", "House_Name": "BlueHeights", "Price": "1200000", "Location": "Bangalore"},
    {"ID": "3", "House_Name": "LakeView", "Price": "950000", "Location": "Hyderabad"},
    {"ID": "4", "House_Name": "Sunshine", "Price": "500000", "Location": "Delhi"},
    {"ID": "5", "House_Name": "HillTop", "Price": "1350000", "Location": "Mumbai"},
]

# Ensure file exists with headers and sample data
if not os.path.exists(FILE_NAME) or os.stat(FILE_NAME).st_size == 0:
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["ID", "House_Name", "Price", "Location"])
        writer.writeheader()
        writer.writerows(sample_data)


def add_data():
    id = input("Enter ID: ")
    name = input("Enter House Name: ")
    price = input("Enter Price: ")
    location = input("Enter Location: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([id, name, price, location])
    print("✅ Data added successfully!")


def search_data():
    search_id = input("Enter ID to search: ")
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] == search_id:
                print("🎯 Found:", row)
                return
    print("❌ ID not found.")


def delete_data():
    delete_id = input("Enter ID to delete: ")
    rows = []

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] != delete_id:
                rows.append(row)

    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["ID", "House_Name", "Price", "Location"])
        writer.writeheader()
        writer.writerows(rows)

    print("✅ Data deleted (if existed).")


def main():
    while True:
        print("\n=== House Price Dataset Menu ===")
        print("1. Add Data")
        print("2. Search Data")
        print("3. Delete Data")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_data()
        elif choice == "2":
            search_data()
        elif choice == "3":
            delete_data()
        elif choice == "4":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
