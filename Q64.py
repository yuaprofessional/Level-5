#Question
#Print pattern using increasing alphabets

#code
n = int(input("No of rows : "))
k = ord("A")
for i in range(n):
    for j in range(i+1):
        print(chr(k) , end = " ")
        k = k+1
    print()