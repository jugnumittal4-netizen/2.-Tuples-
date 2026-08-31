tuplex = (1,2,3,3,2,1)
def new(tuplex):
    e = len(tuplex)-1
    s = 0
    while (s<e):
        if (tuplex[s]!=tuplex[e]):
            return False
        s+=1
        e-=1
    return True
if(new(tuplex)):
    print("tuple is a flip flop")
else:
    print("the tuple is not a flip flop")