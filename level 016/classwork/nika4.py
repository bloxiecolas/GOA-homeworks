#3) მომხმარებელს შეეკითხეთ ასევე დღე როდის სურს ბილეთის დაჯავშნა და თუ ესდღე არის კვირა და თუ არის 18 წლიდან 29 წლამდე მას ეკუთვნის 30% ფასდაკლებას, თქვენ უნდა დაბეჭდოთ რა იქნება ბილეთის ფასი ფასდკალების შემდეგ

age = int (input("whats your age"))
buy = input ("what day on the week do you want to buy a ticket")
price = int (input("enter ticket price"))
discount = price * 30 /100
if buy == "sunday" and age>18 and age<29:
    print (price-discount)