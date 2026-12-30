# Korean Unslop

한국어 원고를 문서의 용도와 독자에 맞게 다듬습니다. [Iron 설치 안내](../../README.md) · [스킬 본문](SKILL.md) · [업무 문체 기준](references/business.md)

## 같은 내용, 두 가지 문체

가상 예시인 구름섬 천문관의 안내문을 사용합니다. 원문은 “비가 오면 실내에서 별자리 영상을 보여 줍니다.”입니다.

|사용 위치|교정 예시|
|---|---|
|보고서의 기능 목록|우천 시 실내 별자리 영상 상영|
|업무 설명이나 메일 본문|비가 오면 실내에서 별자리 영상을 상영합니다.|

문체를 따로 정하지 않은 사내 발표 자료는 두 방식을 함께 씁니다. 제목과 목록을 개조식으로 정리하고, 배경과 판단 근거는 문장으로 설명합니다. 사용자 안내문과 사내 메신저는 상황에 맞는 말투를 유지합니다.

## 요청 예시

- “korean-unslop으로 아래 내용을 보고서체로 바꿔 줘. 일정, 담당자, 검토 상태는 유지해.”
- “다른 부서에 보낼 메일이야. 비즈니스 서술체로 다듬고 회신 기한이 잘 보이게 해 줘.”
- “이 슬라이드 문구를 보고서체와 서술체 두 가지로 보여 줘. 원문에 없는 효과는 추가하지 마.”

## 전후 비교

이 폴더에서 Python 3.10 이상으로 실행합니다. [가상 원고](examples/stargazing-draft.md)와 [교정 예시](examples/stargazing-edited.md)를 내려받은 상태에서 그대로 실행할 수 있습니다.

```sh
python3 scripts/business_check.py examples/stargazing-draft.md examples/stargazing-edited.md --mode slides
python3 scripts/count_tells.py examples/stargazing-draft.md --compare examples/stargazing-edited.md
```

첫 명령은 안내 말투가 나타난 줄과 숫자·일부 상태 표현의 증감을 표시합니다. 두 번째는 글 전반의 반복 표현을 비교합니다. 두 도구 모두 원문을 덮어쓰지 않습니다. 숫자의 위치가 바뀌거나 담당자가 달라진 경우에는 건수 차이가 없을 수 있으므로 원문도 함께 확인하세요.

[장르별 지침](references/genres.md) · [PPTX·PDF 처리](references/office.md) · [라이선스](LICENSE)

## 1.2.0에서 바뀐 점

- 일반 문서와 슬라이드를 구분합니다. 메일이나 보고서 본문만 검사할 때는 `--mode prose`를 지정합니다.
- `## 1페이지`, `## 2쪽`, `## Slide 3`처럼 번호를 붙인 마크다운 제목을 기준으로 수치와 상태를 페이지별로 비교합니다. 제목이 없으면 한 구간으로 처리합니다.
- 발표 자료에서는 한 목록에 두 문장 이상이 들어간 줄, 80자를 넘긴 항목, 서술형 항목이 집중된 구간을 표시합니다. 화살표가 두 개 이상인 흐름도는 장문 목록에서 분리합니다. 이 기준은 검토 대상을 좁히기 위한 값입니다.
- 실제 PPTX의 글상자 너비나 같은 페이지 안에서 바뀐 숫자의 귀속은 확인할 수 없습니다. 문장과 실제 화면을 함께 확인하세요.
- [최종 검증 절차](references/staged-review.md)를 참고하세요. 회귀 검사는 `python3 scripts/test_business_check.py`로 실행합니다.
