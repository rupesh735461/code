p= int(input("enter  hoe many value you want:-"))
n=[] # 2 1 5 1 3 2
for val in range(p):
    a=int(input())
    n.append(a)
k=int(input("according to howmany value you want to divide:-"))
max=0
temp=0
count=0
for val in n: # 2 1 5
    temp+=val
    count+=1
    if count==k:
        if temp>max:
            max=temp
            temp=0
        continue


    


        
