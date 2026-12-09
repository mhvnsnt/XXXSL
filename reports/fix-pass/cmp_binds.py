import re, math, sys
bad = []; good = 0; tot = 0
for line in open(sys.argv[1]):
    if '|' not in line: continue
    tot += 1
    name = line.split('|')[0]
    nums = [float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?', line)]
    d = math.dist(nums[0:3], nums[12:15])
    if d > 0.01: bad.append((name, round(d, 3)))
    else: good += 1
print(sys.argv[1], 'binds', tot, 'origin-match', good, 'MISMATCH', len(bad), bad[:10])
