def pattern1():
    n = int(input("Enter Value:"))
    for i in range(1,n+1):
        print('*'*i + " "*(2*n - 2*i) + "*"*i)
    for i in range(n-1,0, -1):
        print('*'*i + " "*(2*n - 2*i) + "*"*i)

def pattern2():
    n = int(input("Enter Value:"))
    print('*'*n)
    for i in range(1,n-1):
        print('*'+ ' '*(n-2) + '*')
    print('*'*n)
def pattern3(n):
    for i in range(2*n-1):
        for j in range(2*n-1):
            top = i
            left = j
            bottom = (2*n- 2)-i
            right = (2*n - 2) - j
            print(n - min(top, left, bottom, right), end = ' ')
        print()

pattern3(4)