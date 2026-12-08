#!/usr/bin/env python3
"""CMU batch-2 categorizer: keyword rules consistent with batch 1's
category names (walk/run/jump/kick/punch/throw/sport/contact/dance/
fall/getup/misc), derived from batch 1's own desc->cat assignments.
First matching rule wins; description is the primary text, the subject
header is used when the description is Unknown/empty, and for the
sport-ball disambiguation batch 1 applied (Basketball Jump Shot=sport,
Basketball Free Throw=throw)."""
import re

def _has(text, *words):
    return any(w in text for w in words)

def categorize(desc, header=''):
    d = (desc or '').lower()
    h = (header or '').lower()
    if d.startswith('unknown') or not d:
        d = h
    # getup before fall ("get up" clips often start on the floor)
    if _has(d, 'get up', 'getup', 'stand up', 'rising', 'rise from'):
        return 'getup'
    if _has(d, 'fall', 'stumble', 'stumb', 'trip', 'slip', 'tumble',
            'collapse'):
        return 'fall'
    if _has(d, 'dance', 'charleston', 'macarena', 'salsa', 'disco',
            'vogue', 'chicken dance'):
        return 'dance'
    if _has(d, 'karate', 'kata', 'arm wrestle', 'push', 'wrestl',
            'tackle', 'grappl', 'martial', 'kung fu', 'fight'):
        return 'contact'
    if _has(d, 'punch', 'boxing', 'uppercut'):
        return 'punch'
    if 'kick' in d:
        return 'kick'
    if _has(d, 'throw', 'toss', 'catch', 'pitch'):
        return 'throw'
    # sport-ball handling before generic jump (batch-1 precedent)
    ball = _has(d, 'basketball', 'football', 'baseball', 'soccer',
                'volleyball', 'tennis') or _has(h, 'basketball',
                'football', 'baseball', 'soccer', 'volleyball', 'tennis')
    if ball and _has(d, 'shot', 'shoot', 'lay up', 'layup', 'dribble',
                     'pivot', 'offensive', 'defensive', 'pass', 'dunk'):
        return 'sport'
    if _has(d, 'offensive', 'defensive', 'pivoting'):
        return 'sport'
    if _has(d, 'jump', 'hop', 'leap', 'vault'):
        return 'jump'
    if re.search(r'\brun\b|\brunning\b|\bjog\b|\bjogging\b|\bsprint', d):
        return 'run'
    if ball or _has(d, 'skateboard', 'golf', 'swim', 'rowing', 'bicycl',
                    'cycling') or _has(h, 'skateboard', 'basketball',
                    'football', 'baseball', 'soccer', 'golf', 'swim'):
        return 'sport'
    if _has(d, 'walk', 'stroll', 'march', 'wander', 'sneak', 'stride'):
        return 'walk'
    return 'misc'

if __name__ == '__main__':
    import json
    sel = json.load(open('/home/hatch/workspace/xxxsl-recovery/cmu-batch1/selection.json'))
    agree = 0
    misses = []
    for e in sel:
        c = categorize(e['desc'], e.get('header', ''))
        if c == e['cat']:
            agree += 1
        else:
            misses.append((e['desc'], e['cat'], c))
    print(f"batch-1 agreement: {agree}/{len(sel)}")
    for m in misses:
        print("  MISS:", m)
