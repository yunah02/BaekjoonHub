'''
4153. 직각 삼각형

직각 삼각형인지 아닌지 구분하시오

맞으면 -> right
틀리면 -> wrong

'''


while True:
    a, b, c = map(int, input().split())
    if a == 0  and b == 0 and c == 0:
        break

    max_num = max(a, b, c)
    if max_num ** 2 == a**2 + b**2 + c**2 - max_num ** 2 :
        print('right')
    else:
        print('wrong')
