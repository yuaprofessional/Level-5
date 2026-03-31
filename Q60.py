#Question
#Print a pyramid of stars

#code
n = int(input("No of rows : "))
K = 1
for i in range(n):
    for j in range(n-i,1,-1):
        print(end= "  ")
    for j in range(K):
        print("*",end = " ")
    K = K + 2
    print()