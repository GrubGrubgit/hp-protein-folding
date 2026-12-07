import sys, json
sys.path.insert(0, 'src')
from fold import ground_state_sym
from itertools import product
uniques = []
for tup in product('HP', repeat=8):
    seq = ''.join(tup)
    e, c, w = ground_state_sym(seq)
    if c == 1:
        uniques.append(seq)
json.dump({'n': 8, 'total': 256, 'unique': len(uniques), 'sequences': uniques},
          open('results/design8.json', 'w'), indent=1)
print('N=8 unique=%d' % len(uniques), flush=True)
