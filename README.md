# iron-plugin

Codex에서 필요한 스킬만 골라 설치할 수 있습니다.

| 스킬 | 용도 |
| --- | --- |
| [game-studio](game-studio/README.md) | Godot 게임 제작과 플레이 테스트 |
| [model-routing](model-routing/SKILL.md) | 구독 한도와 작업 난이도에 맞춰 단계별 모델과 effort 선택 |
| [korean-unslop](korean-unslop/SKILL.md) | 한국어 글에서 번역투, 상투적인 표현과 반복을 찾아 다듬기 |

## 설치

Codex에서 아래 문장을 보내세요. 필요한 폴더만 지정해도 됩니다.

> https://github.com/sangwookp9591/iron-plugin 에서 game-studio, model-routing, korean-unslop 폴더를 개인 스킬로 설치해 줘. 같은 이름이 이미 있으면 차이를 먼저 알려줘.

프로젝트 전용으로 쓰려면 원하는 폴더 전체를 프로젝트의 `.agents/skills/` 아래에 복사하세요.

## 사용 예시

- `$model-routing` 이번 작업을 조사, 구현, 검증으로 나누고 현재 쓸 수 있는 모델과 선택 이유를 알려줘.
- `$korean-unslop` 다음 공지에서 AI가 쓴 듯한 표현을 줄여줘. 날짜와 담당자, 확정 여부는 그대로 유지해 줘.

한국어 문체 교정에는 [문체 표지 집계](korean-unslop/scripts/count_tells.py)와 [PPTX 문단 추출 및 편집](korean-unslop/scripts/office_text.py) 스크립트가 포함됩니다. Python 3 표준 라이브러리로 실행할 수 있습니다.

두 스킬의 출처는 [aing-plugins의 스킬 폴더](https://github.com/sangwookp9591/aing-plugins/tree/4210909080f375035a409e162ace50e8abeb40f9/plugins/aing/skills)입니다. 각 폴더에 MIT 라이선스를 포함했습니다. 별도 진행 패널은 포함하지 않습니다.

## [Game Studio · Godot 게임 개발 스킬](game-studio/README.md)

한 문장으로 시작해 첫 플레이, 개선, 검증까지 진행하는 한국어 Codex 스킬입니다. [설원 레이싱 예제](game-studio/assets/frost)와 [품질 점검표](game-studio/references/check.md)를 포함합니다.

> $game-studio 게임 개발은 처음이야. 설원에서 깃발 사이를 달리는 게임을 실행하고 조작법을 알려줘. 첫판이 너무 어려우면 근거를 보고 한 가지씩 개선해 줘.
