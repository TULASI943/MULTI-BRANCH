
# Multi-Branch Retail Inventory Transfer

branches = ["Branch A", "Branch B", "Branch C"]

products = ["Laptop", "Mouse", "Keyboard"]

# Stock available in each branch
# Each row represents one branch
stock = [
    [35, 10, 8],
    [12, 25, 15],
    [18, 12, 5]
]

# Target stock for each product
target = [20, 15, 10]

# Maximum units allowed in one transfer
max_transfer = 10

transfers = []

print("INITIAL STOCK")
for i in range(len(branches)):
    print(branches[i], stock[i])

# Check each product
for p in range(len(products)):

    # Find branches having shortage
    for receiver in range(len(branches)):

        while stock[receiver][p] < target[p]:

            shortage = target[p] - stock[receiver][p]
            transfer_done = False

            # Find a branch having surplus
            for donor in range(len(branches)):

                if stock[donor][p] > target[p]:

                    surplus = stock[donor][p] - target[p]

                    # Calculate transfer quantity
                    quantity = min(
                        surplus,
                        shortage,
                        max_transfer
                    )

                    # Update stock after transfer
                    stock[donor][p] -= quantity
                    stock[receiver][p] += quantity

                    transfers.append([
                        branches[donor],
                        branches[receiver],
                        products[p],
                        quantity
                    ])

                    transfer_done = True
                    break

            # Stop if no branch has surplus
            if not transfer_done:
                break

# Display transfer report
print("\n===== STOCK TRANSFER REPORT =====")

if len(transfers) == 0:
    print("No transfers required.")
else:
    for transfer in transfers:
        print(
            transfer[0], "->", transfer[1],
            "| Product:", transfer[2],
            "| Quantity:", transfer[3]
        )

# Display final stock
print("\n===== FINAL STOCK =====")

for i in range(len(branches)):
    print(branches[i])

    for p in range(len(products)):
        print(products[p], ":", stock[i][p])

# Display remaining shortages
print("\n===== REMAINING SHORTAGES =====")

shortage_found = False

for i in range(len(branches)):
    for p in range(len(products)):

        if stock[i][p] < target[p]:
            shortage_found = True
            print(
                branches[i],
                products[p],
                "Shortage:",
                target[p] - stock[i][p]
            )

if not shortage_found:
    print("No remaining shortages.")
