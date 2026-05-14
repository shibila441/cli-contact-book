contacts={}
def add_contact(contacts):
    user_name=input("enter the name you want to add:")
    user_number=input("enter the number you want to add:")
    contacts[user_name]=user_number
    print(f"{user_name} added succesfully")

def view_contact(contacts):
    if contacts:
        for user_name,user_number in contacts.items():
            print(user_name,":",user_number)
    else:
        print("no contact available")
def remove_contact(contacts):
    contact_to_remove=input("enter the contact you want to remove:")
    if contact_to_remove in contacts:
        del contacts[contact_to_remove] 
        print("removed successfully")
    else:
        print("no contact found" )      
while True:
    print("_____contactbook___")
    print("1.add")
    print("2.view")
    print("3.remove")
    print("4.exit")
    choice=input("enter your choice:")
    if choice=="1":
        add_contact(contacts)
    elif choice=="2": 
        view_contact(contacts)
    elif choice=="3":
        remove_contact(contacts)
    elif choice=="4":
        print("goodbye")
        break
    else:
        print("enter valid choice")