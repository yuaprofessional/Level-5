#Question
#Print inverted triangle of stars

#code
n = int(input("No of rows : "))
K = n
for i in range(n,0,-1):
    for j in range(0,n-i):
        print(end="  ")
    for j in range(K):
        print("*",end=" ")
    K = K - 2
    print()
