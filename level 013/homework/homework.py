#1) მომხმარებელს შეაყვანინე ორი რიცხვი. დაბეჭდე, პირველ რიცხვზე მეტია თუ არა მეორე რიცხსზე

num1 = int (input("enter any num"))
num2 = int (input("enter any num"))

print (num1>num2)


#2) მომხმარებელს შეაყვანინე გამოცდის ქულა. შეამოწმე, აიღო თუ არა მან 50 ან მეტი ქულა.

tryingcoin = int (input("whats your score"))
print (tryingcoin>=50)


#3) მომხმარებელს შეაყვანინე ტემპერატურა. შეამოწმე, არის თუ არა ტემპერატურა 30 გრადუსზე მეტი.

temp = int (input("what temp"))
print (temp>30) 




#4) მომხმარებელს შეაყვანინე რიცხვი. შეამოწმე, უდრის თუ არა ის ნულს.
num4 = int (input("enter any num"))
print (num4==0)



#5) მომხმარებელს შეაყვანინე მართკუთხედის სიგრძე და სიგანე. გამოთვალე ფართობი და შეამოწმე, 
# მეტია თუ არა ის 100-ზე. (ფართობის დასათვლელად მართკუთხედის სიგრძე გაამრავლეთ სიგანეზე)


size = int (input("what num"))
width = int (input("what num"))
result = size*width
print (result>100)




#6) მომხმარებელს შეაყვანინე ორი ადამიანის ხელფასი. შეამოწმე:
# პირველი ადამიანის ხელფასი მეტია თუ არა მეორისაზე.
# აქვთ თუ არა თანაბარი ხელფასი.


firstperson = int (input("whats his balance"))
secondperson = int (input("whats his balance"))
print (firstperson>secondperson)
print (secondperson==firstperson)


#7) მომხმარებელს შეაყვანინე ორი ადამიანის ასაკი.
#  გამოთვალე ასაკებს შორის სხვაობა და შეამოწმე, არის თუ არა სხვაობა 5 წელზე მეტი.
firstperson2 = int (input("what year"))
secondperson2 = int (input("what year"))
result2 = firstperson2-secondperson2
print (result2>5)



#8)მომხმარებელს შეაყვანინე ანგარიშზე არსებული თანხა და პროდუქტის ფასი. 
# შეამოწმე, საკმარისია თუ არა თანხა პროდუქტის შესაძენად.
productprice = int (input("whats the price"))
balance = int (input("enter you balance"))
print (productprice<=balance)



#9)მომხმარებელს შეაყვანინე სპორტსმენის ასაკი და სიმაღლე. შეამოწმე:
# არის თუ არა მისი ასაკი 18 ან მეტი.
# არის თუ არა მისი სიმაღლე 180 სმ-ზე მეტი.

age1 = int (input("whats his age"))
height = int (input("whats his height"))
print (age1>=18)
print (height>180)



#10) მომხმარებელს შემოაყვანინე ორი მეგობრის სახელი და შემდეგ შეადარე ისინი  ერთმანეთს,
#  ახსენი როგორ შესრულდა შედარება და რატომ გამოიტანა ასეთი პასუხი.

friend = input ("whats your friends name")
friend2 = input ("whats your friends name")
print (friend>friend2)
#თუ პირველი მეგობრის სახელი უფრო დიდია, და მეორესი პატარა, ამას აჩვენებს რომ true არის მაგრამ თუ შევატრიალეთ, არა