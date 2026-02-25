def average(i):
    sum=0
    for x in i:
        sum=sum+x
    n=len(i)
    return sum/n
i=[10,20,30,40,20]
print(average(i))