import csv
print("="*50)
print("           INVENTORY MANAGEMENT SYSTEM          ")
print("="*50)
restock_item=[]
with open("inventory.csv","r") as file:
    data=csv.DictReader(file)
    for row in data:
        item=row["item_name"]
        try:
            quantity=int(row["quantity"])
            reorder_threshold=int(row["reorder_threshold"])
        except ValueError:
            print(f"Invalid data for{row['item_name']}")
        if quantity<reorder_threshold:
            reorder_quantity=reorder_threshold-quantity
            print(f"{item} needs restocking.")
            print(f"Current Stock {quantity}")
            print(f"Reorder quantity {reorder_quantity}")
            restock_item.append({"item":item,
                                  "quantity":quantity,
                                  "threshold": reorder_threshold,
                                  "reorder_quantity":reorder_quantity
            })
with open("restock_report.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Item","Quantity","threshold","Reorder Quantity"])
    for item in restock_item:
        writer.writerow([item['item'],
                         item["quantity"],
                         item["threshold"],
                         item["reorder_quantity"]
        ])
print("restock report created successfully")
print(f"Total number of restock item {len(restock_item)}")
