#1) მომხმარებელს შემოაყვანინეთ მისი სახელი და პაროლი. თუ სახელი არის admin და პაროლი არის 12345, დაბეჭდოს "Login Successful", თუ მომხმარებლის სახელი სწორია, დაბეჭდოს "Incorrect password", თუ მომხმარებლის სახელი არასწორია, დაბეჭდოს "Icorrect username".


name = input ("enter your name")
password = input ("enter your password")

if name == "admin" and password == "12345":
    print ("corrent password")
else :
    print ("Icorrect username")
