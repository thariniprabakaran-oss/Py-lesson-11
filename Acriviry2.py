#Take input
n=int(input("Enter no. of rows: "))
print("Fyold's Triangle: ")
##Outer loop to handke no of rows
l=1
for i in range(n):
    #inner loop to enter no of columns
    for j in range(i+1):
        #Display result
        print(l, end=" ")
        l=l+1
    print()