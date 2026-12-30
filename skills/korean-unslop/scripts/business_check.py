"""Locate changes for review. Plain UTF-8 Markdown only, no network or writes."""
import argparse
from collections import Counter
import json
import re
from pathlib import Path

TONE = re.compile(r"알아서|모아\s*봅|돌린|돌립|알려\s*줍|사람의 몫|한눈에|어떤 .{0,24}인가")
VALUE = re.compile(r"\d{4}-\d{2}(?:-\d{2})?|[+−-]?\d+(?:,\d{3})*(?:\.\d+)?(?:[ \t]*(?:%p|%|억원|만원|원|명|행|건|개|개월|분기|일|월|년|회|번|대|시간|분|초|kg|ms|GB))?")
STATE = re.compile(r"개발\s*예정|확정\s*전|미확정|검토\s*중|읽기\s*전용|시연용|예시\s*화면|승인\s*대기|보류|미승인|미완료|미정|계획|금지|제외|불가|예정|확정|완료|필수|승인|조건부|시범|가상\s*데이터")
PAGE = re.compile(r"^#{1,6}\s*(?:제\s*)?(\d+)\s*(?:페이지|쪽|장)|^#{1,6}\s*(?:page|slide)\s*(\d+)\b",re.I)
LIST = re.compile(r"^\s*(?:[-+*•▶■]|\d+[.)])\s+")
END = re.compile(r"(?:니다|세요|해요|돼요|예요|이에요)(?=[.!?]|\s*$)")
def inspect(text):
    values = Counter(re.sub(r"\s+","",m).replace(",","").replace("번","회") for m in VALUE.findall(text))
    states = Counter(re.sub(r"\s+","",m).replace("확정전","미확정") for m in STATE.findall(text))
    return values,states,[i for i,line in enumerate(text.splitlines(),1) if TONE.search(line)]

def delta(left,right):
    v,s,b=inspect(left)
    w,t,a=inspect(right)
    return dict(tone_lines_before=b,tone_lines_after=a,numbers_removed=v-w,
                numbers_added=w-v,status_removed=s-t,status_added=t-s)

def sections(text):
    parts={}
    key="intro"
    fence=None
    for n,line in enumerate(text.splitlines(),1):
        marker=re.match(r'^\s*(```|~~~)',line)
        if marker:
            if not fence: fence=marker[1]
            elif fence==marker[1]: fence=None
            continue
        if fence or not line.strip() or line.strip()=='---': continue
        m=PAGE.match(line)
        if m:
            key=m[1] or m[2]
            while key in parts: key+='*'
            line=line[m.end():]
        line=re.sub(r"^(\s*)\d+[.)]\s+",r"\1- ",line)
        parts.setdefault(key,[]).append((n,line))
    return parts

def profile(rows):
    bullets=[(n,LIST.sub('',s).replace('**','')) for n,s in rows if LIST.match(s)]
    return dict(flow_lines=[n for n,s in bullets if s.count('→')>=2],
                items=len(bullets),sentence_items=sum(bool(END.search(s)) for _,s in bullets),
                multi_sentence_lines=[n for n,s in bullets if len(END.findall(s))>=2],
                long_lines=[n for n,s in bullets if len(s)>80 and s.count('→')<2],
                endings=sum(len(END.findall(s)) for _,s in rows))

def compare(before,after,mode='slides'):
    left,right=sections(before),sections(after)
    join=lambda rows:'\n'.join(line for _,line in rows)
    data=delta(before,after)
    data.update(mode=mode,section_order_changed=list(left)!=list(right),sections={})
    for key in dict.fromkeys([*left,*right]):
        a,b=left.get(key,[]),right.get(key,[])
        d=delta(join(a),join(b))
        changes={k:v for k,v in d.items() if v and not k.startswith('tone')}
        x,y=profile(a),profile(b)
        flags=[]
        if not a or not b: flags.append('section_added_or_removed')
        if mode=='slides':
            if y['multi_sentence_lines']: flags.append('multiple_sentences_in_item')
            if y['long_lines']: flags.append('check_line_length')
            if y['sentence_items']>=3 and y['sentence_items']*2>=y['items']:
                flags.append('prose_heavy_list')
            if y['endings']>x['endings']: flags.append('more_sentence_endings')
        data['sections'][key]=dict(before=x,after=y,changes=changes,review=flags)
    return data

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('before',type=Path)
    ap.add_argument('after',type=Path)
    ap.add_argument('--mode',choices=['slides','prose'],default='slides')
    a=ap.parse_args()
    print(json.dumps(compare(a.before.read_text(encoding='utf-8-sig'),a.after.read_text(encoding='utf-8-sig'),a.mode),ensure_ascii=False,indent=2))
