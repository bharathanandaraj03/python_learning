impactfactordict = {'A':1,'C':2,'G':3,'T':4}

def genomicrangequery(dna,p,q,m):
    output = []
    for i in range(m):
        leftpos = p[i]
        rightpos = q[i]
        templist = []
        #print(f"leftpos: {leftpos} rightpos: {rightpos} templist: {templist}")
        if leftpos != rightpos:
            for j in range(leftpos,rightpos+1):
                k=dna[j]
                #print(f"K: {k} j: {j} {impactfactordict[k]}")
                templist.append(impactfactordict[k])
        elif leftpos == rightpos:
            templist.append(impactfactordict[dna[leftpos]])
        #print(templist)
        output.append(min(templist))
    return output
dna = "CAGCCTA"
p=[2,5,0]
q=[4,5,6]
print(genomicrangequery(dna,p,q,3))