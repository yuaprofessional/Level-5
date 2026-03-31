#Question
#Print pattern using repeated numbers
#
#code
n = int(input("No of rows : "))
for i in range(n+1):
    for j in range(i):
        print(i,end = " ")
    print()