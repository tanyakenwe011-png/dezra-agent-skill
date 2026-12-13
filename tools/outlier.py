#!/usr/bin/env python3
"""Urutkan baris CSV berdasarkan views terhadap median akun asal."""
import csv, json, statistics, sys
from collections import defaultdict

def rank(rows):
    groups=defaultdict(list)
    for r in rows: groups[r["account"]].append(float(r["views"]))
    medians={a:statistics.median(v) for a,v in groups.items()}
    result=[]
    for r in rows:
        median=medians[r["account"]]
        result.append({**r,"views":float(r["views"]),"account_median":median,
                       "outlier_multiple":round(float(r["views"])/median,3) if median else None})
    return sorted(result,key=lambda x:(x["outlier_multiple"] is not None,x["outlier_multiple"] or 0),reverse=True)
def main():
    with open(sys.argv[1],newline="",encoding="utf-8") as f: print(json.dumps(rank(list(csv.DictReader(f))),indent=2))
if __name__=="__main__": main()
