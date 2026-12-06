# #2) კინოთეატრის ბილეთების ფასი
#    მომხმარებელს შეეკითხეთ ასაკი, თუ 7წლამდე ბავშვისთვის სურს ბილეთი უფასოა(0ლარი)
#    თუ 65 წელს არის გადაცილებული - 50% ფასდაკლება ანუ ნახევარი ფასი
#    თუ არის 18 წლიდან 29 წლამდე მიიღებს 20% ფასდაკლებას

# სხვაშემთხვევაში ფასდაკლებას არ მიიღებს
age = int (input("how old are you"))

if age<7 :
    print("you can go for free")
elif age>65:
    print ("you get 50% off")
elif age>18 and age<29:
    print("you can have 20% off ")
else:
    print("you get no discount")

