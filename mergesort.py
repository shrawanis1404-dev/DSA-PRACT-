def mergesort(a):
    if len(a)<=1:
        return a
    mid=len(a)//2
    left_half=a[:mid]
    right_half=a[mid:]
    left_half=mergesort(left_half)
    right_half=mergesort(right_half)
    return merge(a,left_half,right_half)
def merge(a,left,right):
    new=[]
    i,j=0,0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            new.append(left[i])
            i+=1
        else:
            new.append(right[j])
            j+=1
    new.extend(left[i:])
    new.extend(right[j:])
    return new
n=int(input("enter no of elements:"))
a=[]
for i in range(n):
    x=int(input("Enter number:"))
    a.append(x)
print("Original array:", a)
print("Sorted array:", mergesort(a))

