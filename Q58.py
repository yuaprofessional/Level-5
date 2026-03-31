#Question
#Print a triangle of numbers

#code
n = int(input("No of rows : "))
x = 1
for i in range(1,n + 1):
    for j in range(1,i + 1):
        print(j , end = " ")
    print()