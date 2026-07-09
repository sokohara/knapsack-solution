import time

N = 18
W = 45
w = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
v = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

t1 = time.time()

# DPテーブル
table = [[0] * (W + 1) for _ in range(N + 1)]

# ループ
for i in range(N):
    for j in range(W + 1):
        if j < w[i]:
            # そのまま
            table[i+1][j] = table[i][j]
        else:
            # 入れる場合と入れない場合を比べる
            table[i+1][j] = max(table[i][j], table[i][j - w[i]] + v[i])

# 逆算する
best_list = []
now_w = W
for i in range(N, 0, -1):
    # 値が変わってたら、その品物を使ったということ
    if table[i][now_w] != table[i-1][now_w]:
        best_list.append(i)
        now_w -= w[i-1]

t2 = time.time()

print("最大価値:", table[N][W])
print("選んだ番号:", best_list)
print("実行時間:", t2 - t1)