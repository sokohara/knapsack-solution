import time

# 品物のデータ
N = 18
W = 45
w = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
v = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

t1 = time.time()

best_v = 0
best_list = []
# 組み合わせループ
for i in range(2**N):
    now_w = 0
    now_v = 0
    list = []
    for j in range(N):
        # 品物を選ぶかどうか判断
        # i >> jはフラグ管理と同じ
        if (i >> j) & 1:
            now_w += w[j]
            now_v += v[j]
            list.append(j + 1) 
    if now_w <= W:
        if now_v > best_v:
            best_v = now_v
            best_list = list

t2 = time.time()

# 結果
print("最大価値: ",best_v)
print("選んだ番号: ",best_list)
print("実行時間:", t2 - t1)