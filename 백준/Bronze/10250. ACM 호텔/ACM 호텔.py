'''
10250. ACM호텔

호텔은 손님이 도착하는대로 빈 방 배정함
손님: 호텔 정문으로부터 걸어서 가장 짧은 거리에 있는 방 선호
정문으로 걷는 거리가 가장 짧은 방 배정 프로그램 만듦

호텔 - 직사각형  -> H*W 호텔
W개의 방, H층의 건물, 엘리베이터는 가장 왼쪽에
인접한 두방 사이의 거리는 -> 1임

방번호는 YXX, YYXX 형태
Y나 YY는 층수
XX는 엘리베이터 부터 세었을 때 번호

층수는 상관 X, 뒤에 XX부분이 작은 것 부터 채워져야함

'''

T = int(input())
for tc in range(T):
    H, W, N = list(map(int, input().split()))

    if N % H == 0:
        a = N//H
        b = H

    else:
        a = N//H + 1
        b = N % H

    a = str(a)
    if len(a) == 1:
        a = '0' + a
    b = str(b)

    print(b+a)



