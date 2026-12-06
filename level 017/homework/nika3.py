#3) მომხმარებელს შემოაყვანინე რიცხვი 1-დან 7-მდე. თუ შემოიტანს 1-ს, დაბეჭდე Monday, 2-ზე Tuesday, 3-ზე Wednesday, 4-ზე Thursday, 5-ზე Friday, 6-ზე  Saturday, 7-ზე Sunday. თუ სხვა რიცხვს შეიყვანს, დაბეჭდე "Invalid day".

day = int (input("enter day (0/7)"))

if day == 1:
    print("monday")
elif day == 2 :
    print("tuesday")
elif day == 3 :
    print("wednesday")
elif day == 4 :
    print("thurstay")
elif day == 5 :
    print("friday")
elif day == 6 :
    print("satyrday")
elif day == 7 :
    print ("sunday")
else :
    print ("invalid day")