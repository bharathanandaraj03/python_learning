def find_missing_element(num):
    num.sort()
    #print(num)

    for i in range(0,len(num)):
        if num[i] != i+1:
            return i+1
    return(len(num)+1)

print(find_missing_element([1,2,3,4,5]))
print(find_missing_element([1,2,4,5]))
print(find_missing_element([-1,-3]))

