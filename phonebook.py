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
    main_ls=[]
    with open('contacts.txt', 'r') as file:
        for line in file:
            line=line.strip()
            main_ls.append(line.split(",") )
        
        for row in main_ls:
            #for cols in row:
                # contacts[main_ls[0] + " " + main_ls[1]]=main_ls[2]
                contacts[row[0] + " " + row[1]]= row[2]
        print(contacts)


print(phonebook())