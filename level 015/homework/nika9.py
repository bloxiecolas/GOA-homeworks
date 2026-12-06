#9) მომხმარებელს შემოატანინე ინტერნეტის მოხმარების რაოდენობა - float GB-ებში და ჰკითხე, არის თუ არა მომხმარებელი ახალი აბონენტი - yes/ ან no. თუ მოხმარება 0-ზე ნაკლებია, დაბეჭდე "Invalid usage". თუ მოხმარება 100 GB-ზე მეტია, დაბეჭდე "Unlimited package recommended". თუ მოხმარება 50-დან 100 GB-მდეა და მომხმარებელი ახალი აბონენტია, დაბეჭდე "50% discount on your package". თუ მოხმარება 50-დან 100 GB-მდეა, დაბეჭდე "Standard package recommended". სხვა შემთხვევაში დაბეჭდე "Basic package recommended".


gb = int (input ("enter your gb of storage"))
card = input ("do you have a new card")

if gb < 0 :
    print("invalid usage")
elif gb > 100:
    print("Unlimited package recommended")
elif gb>50 and gb<100 and card == "yes":
    print ("50% discount on your package")
elif gb>50 or gb<100 and card == "no":
    print ("Standard package recommended")
else :
    print ("basic package recomended")





