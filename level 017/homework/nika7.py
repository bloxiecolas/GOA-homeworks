#7) პროგრამას წინასწარ განუსაზღვრე სწორი მომხმარებლის სახელი და პაროლი. correct_username = "admin"  correct_password = "12345" მომხმარებელს შემოაყვანინე ორივე. თუ მომხმარებლის სახელი სწორია, შეამოწმე პაროლი. თუ პაროლიც სწორია, დაბეჭდე "Welcome!"; თუ არასწორია, დაბეჭდე "Wrong password". თუ მომხმარებლის სახელი არასწორია, დაბეჭდე "Wrong username"

log_in = input ("whats your user: ")
log_in2 = int (input("whats the password: "))

if log_in == "admin":
    if log_in2 == 12345:
        print ("welcome")
if not log_in2 == 12345:
        print ("wrong password")
if not log_in == "admin":
        print ("wrong user")
