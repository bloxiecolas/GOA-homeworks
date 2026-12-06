#5) მომხმარებელს შემოაყვანინე ასაკი და აქვს თუ არა ბილეთი - yes ან no. თუ ასაკი 18 ან მეტია: გამოითვალე, თუ ბილეთი აქვს, შეუძლია შესვლა; თუ ბილეთი არ აქვს, ვერ შევა. და თუ ასაკი 18-ზე ნაკლებია, დაბეჭდე "You are too young".

age = int (input("whats your age"))
ticket = input ("do you have a ticket (yes/no)")

if age > 18:
    if age == 18:
        if ticket == "yes":
            print ("you can go in")
    if ticket == "no":
        print ("you cant go in")
else :
    print ("you are too young")