#Contact Book App Features:
#1.Add Contact
#2.View Contact
#3.Update Contact
#4.Delete Contact
#5.Search Contact
#6.Count Total Contacts
#7.Exit App
#
#Dictionary Format:
#Contacts={
#    Name1:{'Name':Name,'Phone Number':Phone Number,'Email Address':Email Address}
#    Name2:{'Name':Name,'Phone Number':Phone Number,'Email Address':Email Address}
#}

Contacts={}

def Add_Contact():
    name = input("Enter Name:").strip()
    if name in Contacts:
        print("Contact Is Already Exists!")
    else:
        Phone_Number = input("Enter Phone Number:").strip()
        Email_Address= input("Enter Email Address:").strip()
        Contacts[name] = {'Phone_Number':Phone_Number,'Email_Address':Email_Address}
        print("Successfully Added")

def View_Contact():
    if Contacts:
        print("-----Contact List-----")
        for name , info in Contacts.items():
            print(f"name:{name},Phone_Number:[info{'Phone_Number'}],Email_Address:[info{'Email_Address'}]")
    else:
        print("Not Found Contact Detail")

def Update_Contact():
    name = input("Enter The Updating Contact Details:").strip()
    if name in Contacts:
        print('Leave Blank To Old Value')
        Phone_Number=input(f"New Phone_Number({Contacts[name]['Phone_Number']})")
        Email_Address=input(f"New Email_Adrdress({Contacts[name]['Email_Address']})")

        if Phone_Number:
            Contacts[name]['Phone_Number'] = Phone_Number
        if Email_Address:
            Contacts[name]['Email_Address'] = Email_Address
        print("Contact Updated Successfully")
    else:
        print("Not Found Contact Detail") 

def Delete_Contact():
    name = input("Enter Deleting Contact Details:").strip()
    if name in Contacts:
         del Contacts[name]
         print("Contact Deleted Successfully")
    else:
        print("Not Found Contact Details")

def Search_Contact():
    name = input("Enter Search Your Contact Details:").strip()
    if name in Contacts:
        print(f"name:{Contacts[name]},Phone_NUmber:{Contacts[name]['Phone_Number']},Email_Address:{Contacts[name]['Email_Address']}")
    else:
        print("Not Found Contact Details")

def Count_Total_Contacts():
    print(f'Total Contact Details:{len(Contacts)}')

def Details():
    while True:
        print("/n ===== Contact Book App Details =====")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Search Contact")
        print("6. Count Total Contacts")
        print("7. Exit") 

        User = input("Please Enter Your Option(1-7):").strip()
        
        if User == '1':
            Add_Contact()
        elif User == '2':
            View_Contact()
        elif User == '3':
            Update_Contact()
        elif User == '4':
            Delete_Contact()
        elif User == '5':
            Search_Contact()
        elif User == '6':
            Count_Total_Contacts()
        elif User == '7':
            print("Exit Out")
            break 
        else:
            print("Invalid Contact Details")

Details()




