n1 = int(input("enter the 1st mark :"))
n2 = int(input("enter the 2nd mark :"))
n3 = int(input("enter the 3rd mark :"))
if(n1>n2):
    if(n2>n3):
        total = n1+n2
    else:
        total = n1+n3
if(n2>n3):
    if(n1>n3):
        total = n1+n2
    else:
        total = n2+n3
else:
    total = n2+n3
print(total)
#average = total/2
#percentage = (total/100)*100
#print("average is:",average)
#print("the percentage is :",percentage)60

