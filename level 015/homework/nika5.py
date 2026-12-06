#5) მომხმარებელს შემოატანინე ნივთის ფასი - float და ჰკითხე, არის თუ არა სტუდენტი - yes ან no. თუ ფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid price". თუ მომხმარებელი სტუდენტია - yes, და ფასი 100 ლარზე მეტია, დაბეჭდე "20% discount". თუ მომხმარებელი სტუდენტია, დაბეჭდე "10% discount". სხვა შემთხვევაში დაბეჭდე "No discount".



price = float(input ("enter the price"))
student = input("are you a student")

if price<0 or price == 0:
    print("invalid price")
elif price>100 and student == "yes":
    print("20% discount")
elif student == "yes":
    print("10% discount")
else :
    print("No discount")


