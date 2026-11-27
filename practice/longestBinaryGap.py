num = 1500
    
def longestBinaryGap(num):
    num = str(format(num,'b'))
    print(num)
    max = 0
    count=0
    for i in num:
        if int(i) ==0:
           count = count+1
        elif int(i)==1:
            count = 0
        if max <= count :
                max = count
    print(max)
longestBinaryGap(num)

