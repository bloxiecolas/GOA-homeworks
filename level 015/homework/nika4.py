#4) მომხმარებელს შემოატანინე პაროლი. თუ პაროლი ცარიელია, დაბეჭდე "Password is empty".
#  თუ პაროლი "python123"-ის ტოლია, დაბეჭდე "Correct password". სხვა შემთხვევაში დაბეჭდე "Wrong password".

password = input("enter your password")

if password == "     " :
    print("password is empty")
elif password == "python123" :
    print("corrent password")
else :
    print("wrong password")