#Take input
print("Half pyramid pattern of stars(*): ")
n=int(input("Enter no. of rows: "))
##Outer loop to handke no of rows
for i in range(n):
    #inner loop to enter no of columns
    for j in range(i+1):
        #Display result
        print("*", end="")
    print()