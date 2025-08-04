n = int (input())
for _ in range (n):
    
    t= list(map(int,input().split()))
    
    a= t.count(1)
        
    if a>=2:
        print("Not now")
        
    else:
        print("Water filling time")
            
            
            