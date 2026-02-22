a=int(input("Enter price for first item: "))    #taking input of first item
b=int(input("Enter price for second item: "))   #taking input of second item
c=int(input("Enter price for third item: "))    #taking input of third item
total=a+b+c
if total>50:
    final=total*0.9 #calculating the discounted price 
    discount=total*0.1  #calculating the discount offered
    print(f"total: {total} , discount: {discount} , final: {final}")
else:
    print(f"total: {total} , final: {final}")

#end