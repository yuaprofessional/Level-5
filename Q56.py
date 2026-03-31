#Question
#Print a square pattern of stars
#
#code
n = int(input("Size of square: "))
for i in range(n):
    for j in range(n):
        print("*" , end =" ")
    print()
    