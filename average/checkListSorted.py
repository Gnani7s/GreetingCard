def issorted(l):
    i=1
    while i<len(l):
        if l[i]<l[i-1]:
            return False
        i+=1
    return True
l=[10,20,60,40]
r=issorted(l)
print(r)
