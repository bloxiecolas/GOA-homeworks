#7) მომხმარებელს შემოატანინე გამოცდის ქულა - int. თუ ქულა 0-ზე ნაკლებია ან 100-ზე მეტია, დაბეჭდე "Invalid score". თუ ქულა 90 ან მეტია, დაბეჭდე "Excellent". თუ ქულა 70-დან 89-მდეა, დაბეჭდე "Good". თუ ქულა 50-დან 69-მდეა, დაბეჭდე "Passed". სხვა შემთხვევაში დაბეჭდე "Failed".



score = int ("whats your score")

if score<0 or score>100:
    print ("invalid score")
elif score >= 90:
    print ("excellent")
elif score > 70 and score < 89:
    print ("good")
elif score>50 and score<69:
    print ("passed")

else:
    print ("failed")