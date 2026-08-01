import csv

# Read stock data
low_stock_items = []

with open("stock.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            item = row["item_name"]
            quantity = int(row["current_quantity"])
            threshold = int(row["reorder_threshold"])

            # Check stock level
            if quantity < threshold:
                # Priority levels
                if quantity <= threshold * 0.25:
                    status = "CRITICAL"
                else:
                    status = "LOW"

                reorder_amount = threshold - quantity

                low_stock_items.append({
                    "item_name": item,
                    "current_quantity": quantity,
                    "reorder_threshold": threshold,
                    "status": status,
                    "reorder_suggestion": reorder_amount
                })

        except (ValueError, KeyError):
            # Skip malformed rows
            print(f"Skipping invalid row: {row}")

# Print report
print("\nRESTOCK NEEDED REPORT")
print("-" * 60)

for item in low_stock_items:
    print(
        f"{item['item_name']:<12} "
        f"Qty: {item['current_quantity']:<4} "
        f"Threshold: {item['reorder_threshold']:<4} "
        f"Status: {item['status']:<9} "
        f"Reorder: {item['reorder_suggestion']}"
    )

# Export report to CSV
with open("restock_report.csv", "w", newline="") as report:
    fieldnames = [
        "item_name",
        "current_quantity",
        "reorder_threshold",
        "status",
        "reorder_suggestion"
    ]

    writer = csv.DictWriter(report, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(low_stock_items)

print("\nReport exported to restock_report.csv")