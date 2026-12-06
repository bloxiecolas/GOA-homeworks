#8) მომხმარებელს შემოაყვანინე მთელი რიცხვი. თუ რიცხვი დადებითია: შეამოწმე, ლუწია თუ კენტი. თუ ლუწია, დაბეჭდე "Positive Even"; თუ კენტია, დაბეჭდე "Positive Odd". თუ რიცხვი უარყოფითია: შეამოწმე, ლუწია თუ კენტი - დაბეჭდე "Negative Even" ან "Negative Odd". თუ ნულია, დაბეჭდე "Zero".


num = int (input ("enter any num"))
even = input ("is the num even: ")

if num % 2 :
    if even == "yes":
        print ("positive even")
    if num % 3 :
        if even == "no":
            print("positive odd")
    if even == "yes":
        if even == "no":
            print("negative even")
else :
    print("zero")