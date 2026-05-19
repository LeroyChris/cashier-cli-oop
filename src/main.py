from module.POS import TransaksiPOS


def main():
    """Run the restaurant cashier command-line interface."""
    print("\n" + "=" * 30)
    print("RESTAURANT CASHIER SYSTEM")
    print("=" * 30)

    customer_name = input("Customer Name: ")
    table_number = int(input("Table Number: "))
    transaction = TransaksiPOS(customer_name, table_number)

    print("--- Order Entry ---")
    while True:
        item_name = input("Menu Item Name (or type 'done'): ")
        if item_name.lower() == "done":
            transaction.print_receipt()
            break

        item_price = float(input(f"Unit Price for {item_name}: "))
        item_quantity = int(input(f"Quantity of {item_name}: "))
        transaction.add_item(item_name, item_price, item_quantity)

    print("\n--- Payment ---")
    while True:
        try:
            amount_paid = float(input("Amount Paid: "))
            if transaction.process_payment(amount_paid):
                break
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")


if __name__ == "__main__":
    main()
