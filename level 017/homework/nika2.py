#2) მომხმარებელს შემოაყვანინე გამოცდის ქულა (0-100).  90-100 — "Excellent";  70-89 — "Good";  50-69 — "Average";  0-49 — "Failed".

score = int (input ("whats your score (0-100)"))

if score > 90:
    if score < 100:
        print ("excelent")
if score > 70:
     if score < 89:
      print ("good")
if score > 50:
    if score<69:
        print ("avarage")
if score > 0:
    if score < 49:
        print ("failed")