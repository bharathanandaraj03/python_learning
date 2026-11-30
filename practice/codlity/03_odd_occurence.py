def odd_occurence_array(num):
    num.sort()
    print(num)
    #num.append(-1)

    for i in range(0,len(num)-1,2):
        if num[i] != num[i+1]:
                return num[i]
                break
    return num[-1]
    
num = [1,2,5,6,2,7,5,6,8,8,7,1,7]
#odd_occurence_array(num)
print(odd_occurence_array([1,2,5,6,2,7,5,6,8,8,7,1,7]))
print(odd_occurence_array([2,3,4,2,3]))
print(odd_occurence_array([-1,-2,3,1,2]))