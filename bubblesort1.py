def bubblesort(a):
    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
    print("sorted array:",a)
n = int(input("Enter number of elements:"))
a = []
for i in range(n):
    x = int(input("Enter number:"))
    a.append(x)
bubblesort(a)