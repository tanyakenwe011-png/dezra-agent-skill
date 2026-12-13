#!/usr/bin/env python3
"""Audit views terhadap median sendiri dan sends per reach."""
import csv,json,statistics,sys
def audit(rows):
    median=statistics.median(float(r["views"]) for r in rows) if rows else 0; out=[]
    for r in rows:
        reach=float(r.get("reach") or 0); sends=r.get("sends")
        out.append({**r,"views":float(r["views"]),
          "outlier_multiple":round(float(r["views"])/median,3) if median else None,
          "sends_per_reach":round(float(sends)/reach,6) if sends not in (None,"") and reach else None})
    return {"median_views":median,"items":sorted(out,key=lambda x:x["outlier_multiple"] or 0,reverse=True)}
def main():
    with open(sys.argv[1],newline="",encoding="utf-8") as f: print(json.dumps(audit(list(csv.DictReader(f))),indent=2))
if __name__=="__main__": main()
