"""Compare Korean business drafts locally. Print review hints, never rewrite."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

TONE = re.compile(r"알아서|모아\s*봅|돌린|돌립|알려\s*줍|사람의 몫|한눈에|어떤 .{0,24}인가")
VALUE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?|\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:%|명|행|건|원|개|개월|일|월|년|회|번))?")
STATE = re.compile(r"개발\s*예정|확정\s*전|미확정|검토\s*중|읽기\s*전용|시연용|예시\s*화면|승인\s*대기|보류")

def inspect(text):
    values = Counter(re.sub(r"\s+","",m).replace(",","").replace("번","회") for m in VALUE.findall(text))
    states = Counter(re.sub(r"\s+","",m).replace("확정전","미확정") for m in STATE.findall(text))
    lines = [i for i,line in enumerate(text.splitlines(),1) if TONE.search(line)]
    return values, states, lines

def compare(before,after):
    v,s,b = inspect(before)
    w,t,a = inspect(after)
    return {"tone_lines_before":b,"tone_lines_after":a,"numbers_removed":v-w,
            "numbers_added":w-v,"status_removed":s-t,"status_added":t-s}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.before.read_text(encoding="utf-8-sig"),
                             args.after.read_text(encoding="utf-8-sig")),ensure_ascii=False,indent=2))
