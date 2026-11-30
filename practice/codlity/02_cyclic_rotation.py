def cyclicrotation(num,k):

    b = num.copy()
    N = len(num)
    
    for i in range(N):
        index = (i+k)%N
        b[index] = num[i]
    print(b)
num = [1,2,3,4]
cyclicrotation(num,2)