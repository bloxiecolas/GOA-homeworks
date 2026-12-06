#4) მომხმარებელს შემოაყვანინე ტემპერატურა ცელსიუსში. 30-ზე მეტი — "Very Hot";  20-30 — "Warm";  10-19 — "Cool";  0-9 — "Cold";  0-ზე ნაკლები — "Freezing".

temp = int (input ("whats the temp"))

if temp > 30:
    print ("very hot")
    if temp > 20:
       if temp < 30:
        print ("warm")
    if temp > 10:
       if temp < 19:
          print ("cool")
    if temp > 0:
       if temp < 9 :
          print ("cold")
else :
   print ("freezing")