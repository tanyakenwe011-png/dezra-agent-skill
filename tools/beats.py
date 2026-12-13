#!/usr/bin/env python3
"""Validasi beat sheet video proses 12-15 detik."""
import json,sys
def check(data):
    beats=data["beats"]; total=round(sum(float(b["seconds"]) for b in beats),3); flags=[]
    if not 12 <= total <= 15: flags.append("total_outside_12_15")
    if beats and float(beats[0]["seconds"])>3: flags.append("opening_over_3_seconds")
    if any(float(b["seconds"])>5 for b in beats): flags.append("beat_over_5_seconds")
    if len(beats)<3: flags.append("too_few_beats")
    clock=0; timeline=[]
    for b in beats:
        timeline.append({"name":b["name"],"start":round(clock,3),"seconds":float(b["seconds"])}); clock+=float(b["seconds"])
    return {"total_seconds":total,"timeline":timeline,"flags":flags,"pass":not flags}
def main(): print(json.dumps(check(json.load(open(sys.argv[1],encoding="utf-8"))),indent=2))
if __name__=="__main__": main()
