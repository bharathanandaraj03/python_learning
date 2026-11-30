def binarygap(num):
    num = bin(num)[2:]
    print(num)
    count = 0
    maxvalue = 0
    for k in num:
        if int(k)==0:
            count = count+1
        else:
            if maxvalue < count:
                maxvalue = count
            count = 0
    return maxvalue
print(binarygap(8))
print(binarygap(100))