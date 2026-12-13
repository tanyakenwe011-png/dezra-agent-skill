#!/usr/bin/env python3
"""Saring kelemahan hook yang terlihat; bukan peramal viral."""
import json,re,sys
WEAK=("hello","hi guys","hey guys","welcome","in this video","stop scrolling")
VAGUE=("amazing","incredible","best ever","you won't believe","satisfying video")
def lint(text):
    t=text.strip(); low=t.lower(); flags=[]; score=100
    if low.startswith(WEAK): flags.append("weak_opening"); score-=35
    if any(x in low for x in VAGUE): flags.append("vague_claim"); score-=15
    if not re.search(r"\d",t): flags.append("no_number"); score-=10
    if len(t)>70: flags.append("too_long"); score-=15
    if len(t.split())<3: flags.append("too_short"); score-=15
    if t.isupper() and len(t)>8: flags.append("all_caps"); score-=10
    return {"hook":t,"score":max(0,score),"flags":flags}
def main():
    lines=[x for x in open(sys.argv[1],encoding="utf-8").read().splitlines() if x.strip()]
    print(json.dumps(sorted((lint(x) for x in lines),key=lambda x:x["score"],reverse=True),indent=2))
if __name__=="__main__": main()
