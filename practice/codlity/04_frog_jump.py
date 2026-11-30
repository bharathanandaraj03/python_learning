def frog_jump(num,p,d):
    counter = 0
    for i in range(1,p,d):
        counter +=1
        print(i)
        if i == p:
            break
    print(counter)
num = [1,2,3,4,6,7]
frog_jump(num,6,2)