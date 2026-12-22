from itertools import product
from collections import Counter
from math import comb

def vertices(n):
    def walk(a,b,x):
        yield tuple(x)
        for j in range(a+1,n+1):
            y=x[:]
            y[j-1]=j-a
            yield from walk(j,b,y)
        for j in range(b+1,n+1):
            y=x[:]
            y[n+j-1]=j-b+max(j-a,0)
            yield from walk(max(j,a),j,y)
    return set(walk(0,0,[0]*(2*n)))

def word(x,n):
    b=0
    w=''
    for j,(u,l) in enumerate(zip(x,x[n:]),1):
        if l>j-b:
            assert not u
            w+='D'
        else:
            assert l in [0,j-b]
            w+=('X' if l else 'U') if u else ('L' if l else 'B')
        if l:b=j
    return w

def diagram(w):
    digits=[]
    pending=False
    for c in w:
        if pending:
            digits.append(4 if c in 'BU' else 5)
            assert c!='D'
            pending=c in 'BL'
        else:
            digits.append('BUXD'.index(c) if c!='L' else 3)
            pending=c=='L'
    assert not pending
    d=[]
    a=False
    for i in digits:
        d.append(((11,22,33,12,13,23) if a else (11,12,33,13))[i])
        a=i>=3
    return tuple(d),sum(i==3 and (j+1==len(digits) or digits[j+1]<4) for j,i in enumerate(digits))

def orbit(d):
    def relabel(c,s,t):
        u,v=divmod(c,10)
        if s:u,v=([0,2,1,3][i] for i in (u,v))
        return 10*v+u if t else 10*u+v
    return {tuple(relabel(c,b[i],b[i+1]) for i,c in enumerate(d)) for b in product(range(2),repeat=len(d)+1)}

prev=Counter()
last=Counter()
older=Counter()
old=Counter()
previous_joint=Counter()
last_joint=Counter()
b=[1,3]
for n in range(6):
    seen=set()
    count=Counter()
    aut=Counter()
    joint=Counter()
    for x in vertices(n):
        w=word(x,n)
        d,k=diagram(w)
        assert k==w.count('D')
        assert d not in seen
        copies=orbit(d)
        assert seen.isdisjoint(copies)
        seen.update(copies)
        exponent=n+1-(len(copies).bit_length()-1)
        assert len(copies)*2**exponent==2**(n+1)
        aut[exponent]+=1
        joint[exponent,d.count(33)]+=1
        count[k]+=1
    assert len(seen)==9**n
    total=sum(count.values())
    if n>=2:
        b.append(4*b[-1]-b[-2])
    assert total==sum(3**(n-j)*comb(n+1,2*j) for j in range((n+1)//2+1))
    assert total==sum(comb(n,j)*b[j] for j in range(n+1))
    assert total==sum(2**k*comb(n+i,k)*comb(n-k,i)
                      for k in range(n+1) for i in range(n-k+1))
    for c in range(n+1):
        assert sum(joint[r,c] for r in range(n+2))==count[c]
        for r in range(n+2):
            numerator={(0,1,0):1,(1,0,0):1,(1,1,0):-3}.get((n,r,c),0)
            assert joint[r,c]==(numerator+5*last_joint[r,c]+last_joint[r-1,c-1]
                               -4*previous_joint[r,c]+previous_joint[r,c-1]
                               -3*previous_joint[r-1,c-1])
    previous_joint,last_joint=last_joint,joint
    if n>=2:
        for k in range(n+1):
            assert count[k]==5*last[k]+last[k-1]-4*prev[k]-2*prev[k-1]
    if n<2:
        assert aut==[Counter({1:1}),Counter({0:1,1:2,2:1})][n]
    else:
        for k in range(n+2):
            assert aut[k]==5*old[k]+old[k-1]-3*(older[k]+older[k-1])
    print(n,len(seen),sum(count.values()),[count[k] for k in range(n+1)],
          [aut[k] for k in range(n+2)])
    older,old=old,aut
    prev,last=last,count
