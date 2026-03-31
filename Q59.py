#Question
#Print numbers in increasing triangle pattern

#code
n = int(input("No of rows : "))
x = 1
for i in range(1,n + 1):
    for j in range(1,i + 1):
        print(x , end = " ")
        x = x + 1
    print()