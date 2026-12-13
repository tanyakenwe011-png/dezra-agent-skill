#!/usr/bin/env python3
"""Periksa caption pendek Dezra secara lokal."""
import json,re,sys
def lint(text):
    t=text.strip(); tags=re.findall(r"#\w+",t); flags=[]
    ctas=len(re.findall(r"\b(follow|comment|share|save|watch)\b",t,re.I))
    if len(t)>300: flags.append("too_long")
    if len(tags)>5: flags.append("too_many_hashtags")
    if ctas>1: flags.append("multiple_ctas")
    if not re.search(r"\d",t): flags.append("no_concrete_number")
    return {"visible_first_125":t[:125],"characters":len(t),"hashtags":tags,"cta_count":ctas,"flags":flags,"pass":not flags}
def main(): print(json.dumps(lint(open(sys.argv[1],encoding="utf-8").read()),indent=2))
if __name__=="__main__": main()
