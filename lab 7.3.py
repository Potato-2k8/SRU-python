seats = 10
book = str(input("Book seat? : "))

while seats != 0 :
     if book == "yes" :
       print("Your seat : ",seats ,"has been booked")
       print("Remaining seats : ", seats-1)
       seats = seats-1
       book = str(input("Book seat? : "))
       
     elif book == "no" :
      print("Your seat is not booked")
      book = str(input("Book seat? : "))
     else :
        print("YES OR NO")