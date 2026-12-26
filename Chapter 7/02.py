def fact (i,n) :
    if n == 0 :
        print(i)

        return
    i = n + i
    fact(i,n - 1)

fact(0,5)