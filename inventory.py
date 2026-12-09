events = [
    {"product_id": "lid-42", "version": 1, "quantity": 8},
    {"product_id": "lid-42", "version": 2, "quantity": 0},
    {"product_id": "lid-42", "version": 1, "quantity": 8},
]

inventory = {}

for event in events:
    product_id = event["product_id"]
    inventory[product_id] = event
    print(product_id, inventory[product_id]["quantity"])