# Iron · 1.7.0

**플러그인 한 개로 작업 지시 코칭, 게임 개발, 모델 선택, 한국어 문체 교정, Obsidian 기록 관리 스킬 다섯 개를 설치합니다.** 사용하는 앱에 해당하는 방법 하나만 선택하세요. 저장소와 마켓플레이스 이름은 `iron-plugin`, 설치할 플러그인 이름은 `iron`입니다.

| 스킬 | 활용 예시 |
| --- | --- |
| [boris-mode](skills/boris-mode/SKILL.md) | 대충 던진 요청을 보리스 체르니식 명령으로 고치고, 부족한 곳을 캐물은 뒤 실행합니다. |
| [obsidian-map](skills/obsidian-map/SKILL.md) | 프로젝트 지도와 인계를 만들고 로컬 MCP로 노트와 링크를 점검합니다. |
| [game-studio](skills/game-studio/README.md) | Godot 설원 레이싱 예제를 실행하고 난이도를 조절합니다. |
| [model-routing](skills/model-routing/README.md) | 구독의 남은 사용량과 작업 수준에 맞는 모델을 고르고 이유를 기록합니다. Claude Code에서는 `/routing`으로 확인합니다. |
| [korean-unslop](skills/korean-unslop/README.md) | 보고서 제목과 목록은 개조식으로, 설명과 메일은 자연스러운 비즈니스 서술체로 다듬습니다. |

## Codex CLI

터미널에 아래 한 줄을 붙여 넣으세요. 이미 마켓플레이스를 등록했다면 두 번째 명령만 실행하세요.

```sh
codex plugin marketplace add sangwookp9591/iron-plugin && codex plugin add iron@iron-plugin
```

`codex plugin list`에서 Iron을 확인하고 새 대화에서 `$game-studio`를 입력하세요. CLI가 plugin 명령을 인식하지 않으면 해당 기능을 지원하는 버전으로 업데이트하세요.

## Claude Code

터미널에서 한 번에 설치합니다.

```sh
claude plugin marketplace add sangwookp9591/iron-plugin && claude plugin install iron@iron-plugin
```

Claude Code 대화창에서는 아래 두 줄을 차례로 실행해도 됩니다.

```text
/plugin marketplace add sangwookp9591/iron-plugin
/plugin install iron@iron-plugin
```

설치 후 `/reload-plugins`를 실행하고 `/iron:boris-mode`, `/iron:korean-unslop`, `/iron:model-routing`, `/iron:game-studio`를 확인하세요.

## Claude Desktop

1. **Customize → Plugins → Add → Add marketplace**를 엽니다.
2. **Add from a repository**에서 `sangwookp9591/iron-plugin`을 입력합니다.
3. 추가한 마켓플레이스에서 **iron**을 선택해 한 번 설치합니다. 조직 계정에서는 외부 마켓플레이스 허용 여부를 확인하세요.

이 패키지는 Claude의 스킬 플러그인이며, Claude Code에서만 쓰는 모델 라우팅 패널이 들어 있습니다. 별도 로컬 MCP 서버나 데스크톱 확장 파일을 설치할 필요가 없습니다.

## Google Antigravity CLI (agy)

```sh
agy plugin install https://github.com/sangwookp9591/iron-plugin
```

`agy plugin list`에서 설치 상태를 확인한 뒤 새 대화를 여세요.

## 1.7.0 변경 사항

- [model-routing](skills/model-routing/README.md)을 새 모델(Opus 5.6, Sonnet 5.6, GPT-6.3 Astra, Gemini 4) 기준으로 바꾸고, 구독의 남은 사용량과 갱신일에 맞춰 모델과 실행 위치를 정하게 했습니다.
- 처음 사용할 때 사용할 구독과 허용 범위를 [설정](skills/model-routing/references/setup.md)합니다.
- 배치 이유와 결과를 [로그](skills/model-routing/references/logging.md)로 남깁니다. Claude Code에서는 `/routing` 패널에서 사용량과 기록을 볼 수 있습니다.

## 1.6.0 변경 사항

- Game Studio에 [캐릭터를 몸부터 만드는 순서](skills/game-studio/references/character.md)를 추가했습니다. 비율, 맨몸, 뼈대, 스키닝, 동작, 옷을 단계별로 승인받으며 진행합니다.
- [3D 인물 동작 지침](skills/game-studio/references/animation.md)을 추가했습니다. 걷기, 공격, 사격, 재장전을 만드는 순서와 손목 꼬임, 팔꿈치 튐, 무기 관통을 막는 방법, 검사 항목을 담았습니다.

## 1.5.0 변경 사항

- Game Studio에 [화면 방식 선택 안내](skills/game-studio/references/look.md)를 추가했습니다. 2D 레이어, 쿼터뷰, 스프라이트 스택, HD-2D, 사실적 3D를 비교하고 도트 크기를 통일하는 방법을 설명합니다.
- `check_render.py`는 켜 두었지만 현재 Godot 렌더러가 지원하지 않는 효과를 찾습니다. 텍스트 형식의 장면, 리소스, 스크립트만 검사합니다.
- 몸을 먼저 만드는 리깅 순서, 기획 문서로 다시 만들기, 테스트가 오류를 잡는지 확인하는 절차를 보강했습니다. [AI 생성 도구](skills/game-studio/references/integrations.md)에는 한국에서의 사용 제한을 포함한 라이선스 조건을 정리했습니다.

## 1.4.0 변경 사항

- Claude Code를 만든 보리스 체르니의 공개 자료를 바탕으로 [boris-mode](skills/boris-mode/SKILL.md)를 추가했습니다. 요청을 “보리스라면 이렇게 말했을 거예요”로 고쳐 이유와 함께 보여 주고, 빠진 목표와 확인 방법을 물어 채운 뒤 실행합니다. `/iron:boris-mode grill`은 실행 전에 끝까지 캐묻습니다. 처음에는 `/iron:boris-mode init`으로 프로젝트에 `verify` 스킬과 위험한 명령의 차단 규칙을 갖추는 [기초 세팅](skills/boris-mode/references/init.md)을 진행하세요. 본인이나 Anthropic이 만든 스킬은 아니며 [출처와 해석](skills/boris-mode/references/sources.md)을 구분해 적었습니다.

## 1.3.0 변경 사항

- Obsidian Map은 일반 Markdown 폴더에서도 동작합니다. 선택형 로컬 MCP는 보관함 한 곳에 연결됩니다. [생성 및 검사 방법](skills/obsidian-map/SKILL.md)을 참고하세요.
- Game Studio에 [대표 장면 검증과 작업 추적](skills/game-studio/references/milestones.md)을 추가했습니다.

## 1.2.1 업데이트

문체 비교에는 가상 행사인 구름섬 천문관의 [원고](skills/korean-unslop/examples/stargazing-draft.md)와 [교정 예시](skills/korean-unslop/examples/stargazing-edited.md)를 사용합니다.

한국어 교정에서 제목, 기능 목록, 지표 설명과 본문을 구분합니다. [원문 대조 도구](skills/korean-unslop/README.md)는 페이지별 숫자와 상태 변화, 한 항목에 여러 문장이 몰린 구간을 보여 줍니다. 기존 게임 개발과 모델 선택 기능은 그대로 유지됩니다.

## 업무 문서 교정 예시

|입력 또는 요청|문구|
|---|---|
|원문|비가 오면 실내에서 별자리 영상을 보여 줍니다.|
|보고서체|우천 시 실내 별자리 영상 상영|
|비즈니스 서술체|비가 오면 실내에서 별자리 영상을 상영합니다.|

[문체별 사용법과 원문 대조 방법](skills/korean-unslop/README.md)을 참고하세요. 예제 문구는 가상 업무 상황을 바탕으로 작성했습니다.

## 첫 사용

> boris-mode init으로 이 프로젝트의 기초 세팅을 진행해 줘.

> boris-mode로 “앱이 좀 느린 것 같은데 빠르게 해 줘”를 보리스라면 어떻게 말했을지 고쳐 주고, 내가 놓친 걸 물어봐 줘.

> korean-unslop을 사용해 “금번 회의를 통해 프로젝트 추진 방향에 대한 논의를 진행했습니다”를 짧은 팀 공지로 다듬어 줘.

> model-routing으로 이번 작업을 조사, 구현, 검증으로 나누고 이 환경에서 선택 가능한 모델을 추천해 줘.

> game-studio로 설원 레이싱 예제를 새 작업 폴더에 복사해서 실행해 줘. 직진만 했을 때와 제대로 조향했을 때 점수를 비교해 줘.

게임 실행은 Godot 4.x가 설치된 환경에서 가능합니다. 문체 분석과 PPTX 편집 스크립트에는 Python 3.10 이상을 권장합니다. 모델 접근 권한, Blender, Cheetah, MCP 서버는 별도로 준비하세요. 기존에 같은 이름의 개인 스킬을 등록했다면 중복을 피하도록 필요한 버전만 활성화하세요.

## 설치 확인

|환경|확인 방법|
|---|---|
|Codex|터미널에서 `codex plugin list` 실행|
|Claude Code|대화창에서 `/plugin`을 열고 설치 목록 확인|
|Claude Desktop|Customize → Plugins에서 Iron 확인|
|Antigravity|터미널에서 `agy plugin list` 실행|

기존 버전을 사용 중이면 앱의 마켓플레이스와 플러그인을 업데이트한 뒤 새 대화를 시작하세요. 플러그인 버전은 1.7.0입니다.

## 개별 설치 및 출처

한 스킬만 쓰려면 `skills/` 아래 해당 폴더 전체를 프로젝트의 `.agents/skills/`로 복사하세요. 이전 버전에서 저장소 루트에 있던 세 폴더를 `skills/` 아래로 옮겼습니다.

[model-routing과 korean-unslop 원본](https://github.com/sangwookp9591/aing-plugins/tree/4210909080f375035a409e162ace50e8abeb40f9/plugins/aing/skills)의 MIT 라이선스는 각 폴더에 보존했습니다. 저장소 전체에는 [MIT 라이선스](LICENSE)를 적용합니다.

[Codex 패키징](https://developers.openai.com/plugins/build/plugins) · [Claude Code 설치](https://code.claude.com/docs/en/plugins/install) · [Claude Desktop 설치](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) · [Antigravity 설치](https://antigravity.google/docs/plugins/)
