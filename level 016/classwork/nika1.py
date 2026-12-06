#   1) მომხმარებელს შემოატანინეთ მისი ასაკი შემდეგ კითხეთ რამდენიხნით სურს მას დროში მოგზაურობა, შემდეგ დაითვალეთ რამდენი წლის იქნება დროში მოგზაურობის შემდეგ და 
# თუ ის იქნება 100 ზე მეტი წლის გამოიტანეთ დაბეჭდეთ "ერრორ" სხვა შემთხვევაში დაბეჭდეთ რომ დროში მოგზაურობა წარმატებით განხორციელდა

age = int (input("enter your age"))
travel = int (input("how many years do you want to travel"))
time = age+travel
if time > 100:
    print ("error")

else :
    print ("good time traveling")