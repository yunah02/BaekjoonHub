

N, M = list(map(int, input().split()))

A = [list(map(int, input().split())) for _ in range(N)]
B = [list(map(int, input().split())) for _ in range(N)]

for i in range(N):
    result_r = []

    for j in range(M):
        total = A[i][j] + B[i][j]
        result_r.append(total)

    print(*result_r)
