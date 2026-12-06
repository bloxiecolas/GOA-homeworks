#) მომხმარებელს შემოაყვანინე რიცხვი. თუ რიცხვი დადებითია, დაბეჭდე "Positive". თუ უარყოფითია, დაბეჭდე "Negative". თუ ნულია, დაბეჭდე "Zero".

num = int (input("enter any num"))

if num % 2:
    print ("positive")
    if num // 2:
        print ("negative")
else:
    print ("zero")