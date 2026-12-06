#6) მომხმარებელს შემოატანინე ხელფასი - float და სამუშაო გამოცდილება წლების მიხედვით - int. თუ ხელფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid salary". თუ გამოცდილება 5 წელზე მეტია, დაბეჭდე "Salary increased by 20%". თუ გამოცდილება 2-დან 5 წლამდეა, დაბეჭდე "Salary increased by 10%". სხვა შემთხვევაში დაბეჭდე "No salary increase".


salary = float (input("enter your salary"))
workyears = int (input("how many years were you working"))

if workyears<0 or workyears==0:
    print("invalid salary")
elif workyears>5:
    print("salary increased by 20%")
elif workyears>2 and workyears<5:
    print ("salary increased by 10%")
else :
    print ("no salary increase")