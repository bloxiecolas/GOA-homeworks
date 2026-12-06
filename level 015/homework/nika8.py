#8) მომხმარებელს შემოატანინე ასაკი - int და ჰკითხე, აქვს თუ არა წევრობის ბარათი - yes ან no. თუ ასაკი 0-ზე ნაკლებია, დაბეჭდე "Invalid age". თუ ასაკი 18 ან მეტია და აქვს წევრობის ბარათი, დაბეჭდე "Welcome! You get a discount.". თუ ასაკი 18 ან მეტია, მაგრამ ბარათი არ აქვს, დაბეჭდე "Welcome!". თუ ასაკი 18-ზე ნაკლებია და აქვს ბარათი, დაბეჭდე "Entry allowed with membership.". სხვა შემთხვევაში დაბეჭდე "Entry not allowed.". 


age = int (input("whats your age"))
card = input ("do you have the membership card")

if age<0:
    print ("invalid age")



elif age>18 and card == "yes":
    print ("welcome! you get a discount")



elif age>18 or card == "no":
    print ("Welcome!")



elif age<18 and card == "yes":
    print ("entry allowed with membership")



else :
    print ("entry not allowed")