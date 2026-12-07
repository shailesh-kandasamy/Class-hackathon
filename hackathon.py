
import csv
from datetime import datetime, date, timedelta


class Pharmacy:
    def __init__(self):
        self.batches = []

    def register_batch(self, medicine, batch_no, quantity, expiry):
        for batch in self.batches:
            if batch["batch_no"] == batch_no:
                print("Error: Duplicate batch number!")
                return

        try:
            expiry_date = datetime.strptime(expiry, "%Y-%m-%d").date()
            if expiry_date < date.today():
                print("Warning: This batch is already expired!")
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD.")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        self.batches.append({
            "medicine": medicine,
            "batch_no": batch_no,
            "quantity": quantity,
            "expiry": expiry_date
        })

        print("Batch registered successfully!")

    def stock_in(self, batch_no, quantity):
        for batch in self.batches:
            if batch["batch_no"] == batch_no:
                if batch["expiry"] < date.today():
                    print("Cannot add stock to an expired batch.")
                    return
                if quantity <= 0:
                    print("Invalid quantity!")
                    return

                batch["quantity"] += quantity
                print("Stock added successfully!")
                return

        print("Batch not found!")

    def stock_out(self, medicine, quantity):
        if quantity <= 0:
            print("Invalid requested quantity!")
            return

        eligible = [
            b for b in self.batches
            if b["medicine"].lower() == medicine.lower()
            and b["expiry"] >= date.today()
            and b["quantity"] > 0
        ]

        eligible.sort(key=lambda x: x["expiry"])

        total = sum(b["quantity"] for b in eligible)

        if total < quantity:
            print("Insufficient stock!")
            print("Available stock:", total)
            return

        remaining = quantity

        for batch in eligible:
            if remaining == 0:
                break

            issued = min(batch["quantity"], remaining)
            batch["quantity"] -= issued
            remaining -= issued

            print("Issued", issued, "from batch:", batch["batch_no"])

        print("Stock issued successfully!")

    def display_stock(self):
        print("\nPHARMACY STOCK")

        for batch in self.batches:
            print(
                batch["medicine"],
                batch["batch_no"],
                batch["quantity"],
                batch["expiry"]
            )

    def low_stock(self, limit=10):
        print("\nLOW STOCK REPORT")

        for b in self.batches:
            if 0 < b["quantity"] <= limit:
                print(b["medicine"], b["batch_no"],
                      b["quantity"])

    def expired_stock(self):
        print("\n--- expired stock report---")

        for b in self.batches:
            if b["expiry"] < date.today() and b["quantity"] > 0:
                print(b["medicine"], b["batch_no"],
                      b["quantity"], b["expiry"])

    def near_expiry(self):
        print("\n NEAR EXPIRY REPORT")

        today = date.today()
        limit = today + timedelta(days=30)

        for b in self.batches:
            if today <= b["expiry"] <= limit and b["quantity"] > 0:
                print(b["medicine"], b["batch_no"],
                      b["quantity"], b["expiry"])

    def save_csv(self):
        with open("pharmacy_stock.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Medicine", "Batch Number",
                "Quantity", "Expiry Date"
            ])

            for b in self.batches:
                writer.writerow([
                    b["medicine"],
                    b["batch_no"],
                    b["quantity"],
                    b["expiry"]
                ])

        print("Data saved to CSV successfully!")


pharmacy = Pharmacy()

while True:
    print("\nPHARMACY MANAGEMENT SYSTEM")
    print("1. Register Batch")
    print("2. Stock In")
    print("3. Stock Out")
    print("4. Display Stock")
    print("5. Low Stock Report")
    print("6. Expired Stock Report")
    print("7. Near Expiry Report")
    print("8. Save to CSV")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        medicine = input("Enter medicine name: ")
        batch_no = input("Enter batch number: ")

        try:
            quantity = int(input("Enter quantity: "))
            expiry = input("Enter expiry date (YYYY-MM-DD): ")
            pharmacy.register_batch(
                medicine, batch_no, quantity, expiry
            )
        except ValueError:
            print("Enter a valid quantity!")

    elif choice == "2":
        batch_no = input("Enter batch number: ")
        try:
            quantity = int(input("Enter quantity: "))
            pharmacy.stock_in(batch_no, quantity)
        except ValueError:
            print("Enter a valid quantity!")

    elif choice == "3":
        medicine = input("Enter medicine name: ")
        try:
            quantity = int(input("Enter requested quantity: "))
            pharmacy.stock_out(medicine, quantity)
        except ValueError:
            print("Enter a valid quantity!")

    elif choice == "4":
        pharmacy.display_stock()

    elif choice == "5":
        pharmacy.low_stock()

    elif choice == "6":
        pharmacy.expired_stock()

    elif choice == "7":
        pharmacy.near_expiry()

    elif choice == "8":
        pharmacy.save_csv()

    elif choice == "9":
        print("Thank you for using Pharmacy System!")
        break

    else:
        print("Invalid choice!")
