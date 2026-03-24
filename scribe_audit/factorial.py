num=5
if(num<0):
    print("Number is grater than 0")

elif(num==0):
    print("the number is zero")

else:
    fact=1
    for i in range(1,num+1):
        fact=fact*i
        print(fact)
