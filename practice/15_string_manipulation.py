str1 = "Jamess"
str1size = len(str1)//2
print(f"{str1[:1]}{str1[str1size]}{str1[-1]}")

str2 = "JhonDipPeta"
str2size = len(str2)//2

print(str2[2:3])

s1 = "Ault" 
s2 = "Kelly"
mid = len(s1)//2
print(s1[:mid]+s2+s1[mid:])


strrv = "PYnatieve"
print(strrv[::-1])
print(strrv.rfind("c"))

strmani = "aaaabbbcccaddda"

for i in range(len(strmani)):
    compchar = strmani[i]
    count = 0

    for j in range(1,len(strmani)):
        if compchar == strmani[j]:
            count += 1
        else:
            count=0
            break
    print(strmani[count],count)