#3) მომხმარებელს შემოატანინე ტემპერატურა - float. თუ ტემპერატურა 0-ზე ნაკლებია, დაბეჭდე "Freezing".
#  თუ ტემპერატურა 0-დან 25-მდეა, დაბეჭდე "Normal". თუ ტემპერატურა 25-ზე მეტია, დაბეჭდე "Hot".

temp = float (input("enter temp"))

if temp<0:
    print ("freezing")
elif temp>0 and temp<25:
    print ("normal")
else :
    print ("hot")