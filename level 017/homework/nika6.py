#6) მომხმარებელს შემოაყვანინე: ანგარიშზე არსებული თანხა, და თანხა, რომლის გამოტანაც სურს. თუ გამოსატანი თანხა ანგარიშზე არსებულ თანხაზე მეტია, დაბეჭდე "Insufficient balance". სხვა შემთხვევაში, შეამოწმე, არის თუ არა გამოსატანი თანხა 0-ზე მეტი. თუ კი, დაბეჭდე დარჩენილი თანხა; თუ არა, დაბეჭდე "Invalid amount".

balance = int (input("whats your balance"))
conve =int  (input ("is your balance more then 0"))
total =  balance - conve

if conve > balance:
    print ("Insufficient balance")
if conve > 0:
    if balance - conve:
        print ("you will have"+total+"balance left")
else :
    print ("invalin amount")
