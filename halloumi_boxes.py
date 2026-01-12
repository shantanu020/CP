def calculate_halloumi_boxes(n,boxes,k):
    if(k>=2):
        print("YES")
    else:
        for i in range(1,n):
            if(boxes[i-1]>boxes[i]):
                print("NO")
                return
        print("YES")

t=int(raw_input())
for _ in range(t):
    n,k=map(int,raw_input().split())
    boxes=map(int,raw_input().split())
    calculate_halloumi_boxes(n,boxes,k)