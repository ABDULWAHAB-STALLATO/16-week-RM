t=int(input())
while t:
    n=int(input())
    a=list(map(int,input().split()))
    b=[]
    b.append(a[0])
    for i in range(1,n):
        # if abs(a[i]-a[i-1])>1:
        #     if (min(a[i],a[i-1])-1)>0:
        #        b.append(min(a[i],a[i-1])-1)
        #     b.append(a[i])
        # elif abs(a[i]-a[i-1])==0: 
        #     b.append(min(a[i],a[i-1]))  
        #     b.append(a[i])
        # else:
        #     b.append(a[i])
       if a[i]<a[i-1]:
           b.append(a[i])
       b.append(a[i])  
        
    print(len(b))           
    for i in b:
        print(i,end=" ")
    print()            
            
    t-=1
    
    # and i!=1