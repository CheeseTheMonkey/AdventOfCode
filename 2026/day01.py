from collections import Counter
from common import read_input
from math import prod


item_nums = read_input(1)
c = Counter(item_nums)
print(prod(int(item[0]) for item in c.most_common(3)))

print(prod(int(item[0]) for item in c.most_common()[-3:]))
