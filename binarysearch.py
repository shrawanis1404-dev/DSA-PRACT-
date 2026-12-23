def binarysearch(a,low,high,key):
    while low<high:
        mid=low+(high-low)//2
        if a[mid]==key:
            return mid
        elif key<a[mid]:
            high=mid-1
        else:
            low=mid+1
    return -1
n=int(input("enter no of elements:"))
a=[]
for i in range(n):
    x=int(input("Enter number:"))
    a.append(x)
print("Original array:", a)
a.sort()
print("sorted array:",a)
key=int(input("Enter number to be searched:"))
result=binarysearch(a, 0, n - 1,key)
if result!=-1:
    print("Number is found at index",result)
else:
    print("Number not found")