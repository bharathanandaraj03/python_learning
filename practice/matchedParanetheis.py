s = "{(()([]))}"
st = []

for c in s:
    if c in "{([":
        st.append(c)
    elif c in "})]":
        if not st or (c==')' and st[-1] != '(') or (c=='}' and st[-1] !='{') or (c==']' and st[-1] !='[') :
            print(False)
            break
        st.pop()
else:
     print(not st)