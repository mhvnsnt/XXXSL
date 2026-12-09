import re, json, sys
idx = open('/home/hatch/workspace/xxxsl-recovery/cmu-batch1/cmu-mocap-index-text.txt', errors='replace').read()
trials = {}
header = ''
subj = None
for line in idx.splitlines():
    m = re.match(r'Subject #(\d+) \((.*)\)', line.strip())
    if m:
        subj = int(m.group(1)); header = m.group(2); continue
    m = re.match(r'(\d+)_(\d+)\t(.*)', line)
    if m:
        s, t, desc = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        trials[(s, t)] = {'s': s, 't': t, 'desc': desc, 'header': header}
print("index trials:", len(trials))
json.dump(list(trials.values()), open('/home/hatch/workspace/xxxsl-recovery/cmu-batch2/index_trials.json', 'w'), indent=1)
