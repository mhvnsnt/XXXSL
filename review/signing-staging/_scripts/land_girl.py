#!/usr/bin/env python3
"""Apply one girl's staging fragments to repo + local data files.
Usage: land_girl.py <staging_slug> <girl_key> [--replace-gap-team TEAM]
Writes into BOTH ~/workspace/xxxsl-git/builds/siren_league_game/league/data
and ~/workspace/xxxsl-game/siren_league_game/league/data. Prints what changed.
"""
import json, sys, csv, io, os

slug = sys.argv[1]
STAGE = os.path.expanduser(f"~/workspace/xxxsl-wiring/signing-staging/{slug}")
REPO_DATA = os.path.expanduser(os.environ.get("REPO_DATA", "~/workspace/xxxsl-git/builds/siren_league_game/league/data"))
LOCAL_DATA = os.path.expanduser("~/workspace/xxxsl-game/siren_league_game/league/data")
replace_gap_team = None
if "--replace-gap-team" in sys.argv:
    replace_gap_team = sys.argv[sys.argv.index("--replace-gap-team") + 1]

row = json.load(open(f"{STAGE}/roster_row.json"))
stat = json.load(open(f"{STAGE}/stat_line.json"))
girl = row["girl"]

def apply_roster(data_dir):
    p = f"{data_dir}/roster.json"
    roster = json.load(open(p))
    existing = [i for i, r in enumerate(roster) if r.get("girl") == girl]
    if existing:
        roster[existing[0]] = row
        action = "updated existing row"
    elif replace_gap_team:
        gaps = [i for i, r in enumerate(roster) if r.get("team") == replace_gap_team and str(r.get("girl", "")).startswith("GAP")]
        if gaps:
            roster[gaps[0]] = row
            action = f"replaced GAP row in {replace_gap_team}"
        else:
            roster.append(row); action = "appended (no GAP found)"
    else:
        roster.append(row); action = "appended new row"
    json.dump(roster, open(p, "w"), indent=1, ensure_ascii=False)
    # CSV mirror
    cols = ["team", "girl", "status", "basketball_position", "football_position", "dual_sport_note", "notes"]
    with open(f"{data_dir}/roster.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in roster:
            w.writerow({c: r.get(c, "") for c in cols})
    return action

def apply_stat(data_dir):
    p = f"{data_dir}/stat_lines.json"
    d = json.load(open(p))
    d["girls"].update(stat)
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
    return f"stat girls now {len(d['girls'])}"

for d in (REPO_DATA, LOCAL_DATA):
    print(d, "->", apply_roster(d), "|", apply_stat(d))
print("girl:", girl)
