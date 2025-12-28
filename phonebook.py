#Dicitonary based phonebook
#Features:
    # -Adding to phonebook
    # -searching in phonebook
    # -Adding to textfile
    # -When displaying contacts it should be in alhabetical order
    
with open('contacts.txt', 'r') as file:
    for line in file:
        print(line.split(","))
