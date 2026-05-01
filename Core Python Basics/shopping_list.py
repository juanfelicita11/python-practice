# Asks user to input items one by one (type 'done' to finish)
# Stores items in a list
# Prints the full list sorted alphabetically
# Shows total item count

Shopping_list = []

while True:
    item = input("Enter an item (type 'done' to finish): ")
    if item.lower() == 'done':
        break
    Shopping_list.append(item)

# Sort the list alphabetically
Shopping_list.sort()

# Print the sorted list
print("\nYour shopping list:")

for item in Shopping_list:
    print(item)

# Show total item count
print(f"\nTotal items in your shopping list: {len(Shopping_list)}")