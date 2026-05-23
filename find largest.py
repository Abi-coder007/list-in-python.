def largest (a,b,c):
    if a > b and a > c:
        print(f"{a}is greater than {b}and {c}")
    elif a < b and b > c:
        print(f"{b}is greater than {c}and {a}")
    else:
        print("c is greater")

largest(1,2,3)


'''
c is greater
'''