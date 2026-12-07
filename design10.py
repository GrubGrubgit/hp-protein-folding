import sys, json
sys.path.insert(0, 'src')
from fold import ground_state_sym
from itertools import product
prefix = sys.argv[1]
uniques = []
n_total = 0
for tup in product('HP', repeat=10 - len(prefix)):
    seq = prefix + ''.join(tup)
    e, c, w = ground_state_sym(seq)
    n_total += 1
    if c == 1:
        uniques.append({'seq': seq, 'E': e, 'walk': w})
json.dump({'prefix': prefix, 'total': n_total, 'unique': len(uniques),
           'sequences': uniques},
          open('results/design10_%s.json' % prefix, 'w'), indent=1)
print('prefix=%s total=%d unique=%d saved' % (prefix, n_total, len(uniques)), flush=True)
