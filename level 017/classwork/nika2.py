#2) მომხმარებელს შემოაყვანინეთ მთელი რიცხვი. თუ რიცხვი დადებითია და ლუწია, დაბეჭდოს "Positive even number", თუ რიცხვი დადებითია და კენტია, დაბეჭდოს "positive odd number", თუ რიცხვი უარყოფითია, დაბეჭდოს "Negative number", თუ რიცხვი ნულის ტოლია, დაბეჭდოს "Zero."

num1 = int (input("enter any num"))

if num1 % 2  and num1>0:
    print ("positive even number")

elif num1 % 2 and num1 > 0:
    print ("positive odd number")

elif num1 < 0:
    print ("negative number")

else :
    print ("zero")




    