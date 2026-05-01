# Instructions
# Lets user add contacts (name + phone number)
# Stores them in a dictionary (name as key, phone as value)
# User can search for a contact by name
# If found, prints their number. If not found, says "Contact not found" and prompts to search again until they choose to exit.


contact_book = {}

while True:
    name = input('Enter contact name: ')
    phone_number = input('Enter phone number: ')

    contact_book[name] = phone_number
    
    another = input('Add another contact? (yes/no): ')
    if another.lower() == 'no':
        print("Finished adding contacts. You can now search for contacts.")
        break

while True:
    search_name = input('Enter name to search: ')
    if search_name in contact_book:
        print(f"{search_name}'s phone number is: {contact_book[search_name]}")
    else:    
        print("Contact not found")
    
    again = input('Search for another contact? (yes/no): ')
    if again.lower() == 'no':
        print("Exiting contact book. Goodbye!")
        break
    

