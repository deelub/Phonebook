#Dicitonary based phonebook
#Features:
    # -Adding to phonebook
    # -searching in phonebook
    # -Adding to textfile
    # -When displaying contacts it should be in alhabetical order
    


def displayPhonebook():  #Numbers should be displayed in ascension 
    display_template="""
       Contacts                                   Number      
       _______________________________________________________
       A                                         
    
       Name Surname                             09 786 26371
       
    """
    
def phonebook():
    contacts={}
    sorted_contacts={}
    main_ls=[]
    with open('contacts.txt', 'r') as file:
        for line in file:
            line=line.strip()
            main_ls.append(line.split(",") )
        
        for row in main_ls:
                contacts[row[0] + " " + row[1]]= row[2]
        # print(contacts)
    
    sorted_keys=sorted(contacts.keys())     
    for i in sorted_keys:
        for j in contacts:
             if j==i:
                 sorted_val=contacts.get(i)
                 sorted_contacts[j]=sorted_val   #Sorted contacts which we will use for fromattting
                 pass
    
    print(f"Name Surname            Number")
    for person in sorted_contacts:
        print(person  + sorted_contacts.get(person))
             
    print(sorted_contacts)

print(phonebook())