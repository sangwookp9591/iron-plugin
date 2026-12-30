### 파일이 PPT나 PDF일 때

- **기본 스킬이 있으면 먼저 쓴다.** PPTX는 Anthropic `pptx` 스킬의 `slide_text.py`가 표와 차트 데이터까지 뽑고, 고친 뒤에는 그 스킬의 `validate.py --original <원본>`으로 PowerPoint가 거부할 부분이 없는지 확인한다. 렌더링 도구(LibreOffice, Poppler)가 있으면 고친 장을 렌더링해 글이 길어져 넘친 곳을 본다. PDF는 `pdf-viewer` 플러그인으로 고친 문장 위치를 페이지 위에 주석으로 보여 줄 수 있다. 각 스킬의 SKILL.md를 읽고 그 지시를 따른다.
- **PPT(.pptx):** `scripts/office_text.py`로 문단을 뽑고, 고친 문단만 JSON으로 만들어 새 파일에 다시 넣는다. 서식, 이미지, 손대지 않은 슬라이드는 그대로 남는다. 표준 라이브러리만 쓰므로 설치가 필요 없다.
  ```bash
  python3 <스킬>/scripts/office_text.py extract deck.pptx --json deck.paras.json --md deck.txt   # --notes로 발표자 노트 포함
  # deck.txt를 2단계처럼 세고, 고칠 문단만 {"slide3:p2": "새 문장"} 형식으로 edits.json에 쓴다
  python3 <스킬>/scripts/office_text.py apply deck.pptx edits.json deck.unslop.pptx
  python3 <스킬>/scripts/office_text.py extract deck.unslop.pptx   # 바뀐 결과 확인
  ```
  한 문단 안에 굵게, 기울임처럼 서식이 섞여 있으면 고친 문단은 첫 조각의 서식으로 합쳐진다. 그런 문단이 있었으면 변경 요약에 적는다. 문단을 빈 문자열로 주면 내용이 지워지고 빈 줄이 남는다. 슬라이드를 늘리거나 줄이거나 문단을 새로 만드는 일은 하지 않는다. 그런 수정이 필요하면 슬라이드별 고친 글을 주고 사용자가 옮기게 한다. `.ppt`(구형)는 PowerPoint에서 `.pptx`로 저장해 달라고 한다.
- **PDF:** Read 도구로 읽는다(10쪽이 넘으면 `pages`로 나눠 읽는다). PDF는 고쳐 쓴 파일을 만들지 않는다. 페이지별로 "원문 → 고친 글"을 돌려주고, 원본 파일(PPT, Word, 한글)이 있으면 그 파일을 주면 직접 고칠 수 있다고 알린다. 스캔본이라 텍스트가 안 읽히면 그렇다고 말한다.
- 발표 자료와 PDF 보고서는 개조식과 명사 종결이 정상 형식이다. `references/genres.md`의 "발표 자료(PPT)·PDF 보고서" 절을 꼭 읽는다.
