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
   
    with open('contacts.txt', 'r') as file:
        for line in file:
            print(line.split(","))
