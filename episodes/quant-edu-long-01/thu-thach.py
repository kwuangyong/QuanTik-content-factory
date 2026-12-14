"""Chạy bằng Python 3. Dùng dữ liệu giá mô phỏng từ de-bai.csv."""
from pathlib import Path
from csv import DictReader
from itertools import permutations
from collections import Counter
from statistics import mean
with Path(__file__).with_name("de-bai.csv").open() as f:
    moves = tuple(int(row["close"])-int(row["open"]) for row in DictReader(f))

def scores(d):
    old = sum(x for x in d if x>0)
    corrected = sum(today for yesterday,today in zip(d,d[1:]) if yesterday>0)
    return old, corrected

print("Gốc",moves,scores(moves))
print("Đảo ngược",moves[::-1],scores(moves[::-1]))
# Mỗi vị trí là một thẻ riêng, kể cả khi số ghi trên hai thẻ bằng nhau.
counts = Counter(scores(p) for p in permutations(moves))
assert set(old for old,new in counts)=={8}
print("Số cách xếp thẻ",sum(counts.values()))
print("Điểm mới và số cách",sorted((new,n) for (old,new),n in counts.items()))
print("Trung bình",mean(new for old,new in counts.elements()))
print("Bản sửa có lãi",sum(n for (_,new),n in counts.items() if new>0))
print("Ví dụ",next(p for p in permutations(moves) if scores(p)[1]==5))
assert scores(moves)==(8,-5) and scores(moves[::-1])==(8,1)
assert sum(counts.values())==40320
assert (min(n for o,n in counts),max(n for o,n in counts))==(-7,7)
assert {sum(d) for d in permutations(moves)}=={1}
with Path(__file__).with_name("phan-bo.csv").open("w") as f:
    f.write("points,old,corrected,always_in\n")
    for k in range(-7,9):
        f.write(f"{k},{40320 if k==8 else 0},{counts[8,k]},{40320 if k==1 else 0}\n")
