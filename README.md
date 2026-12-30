# Iron

**플러그인 한 개로 게임 개발, 모델 선택, 한국어 문체 교정 스킬 세 개를 설치합니다.** 사용하는 앱에 해당하는 방법 하나만 선택하세요. 저장소와 마켓플레이스 이름은 `iron-plugin`, 설치할 플러그인 이름은 `iron`입니다.

| 스킬 | 활용 예시 |
| --- | --- |
| [game-studio](skills/game-studio/README.md) | Godot 설원 레이싱 예제를 실행하고 난이도를 조절합니다. |
| [model-routing](skills/model-routing/SKILL.md) | 현재 사용할 수 있는 모델 중 조사, 구현, 검증에 적합한 모델을 고릅니다. |
| [korean-unslop](skills/korean-unslop/SKILL.md) | 공지, 보고서, 발표 자료의 번역투와 상투적인 표현을 줄입니다. |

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

설치 후 `/reload-plugins`를 실행하고 `/iron:korean-unslop`, `/iron:model-routing`, `/iron:game-studio`를 확인하세요.

## Claude Desktop

1. **Customize → Plugins → Add → Add marketplace**를 엽니다.
2. **Add from a repository**에서 `sangwookp9591/iron-plugin`을 입력합니다.
3. 추가한 마켓플레이스에서 **iron**을 선택해 한 번 설치합니다. 조직 계정에서는 외부 마켓플레이스 허용 여부를 확인하세요.

이 패키지는 Claude의 스킬 플러그인입니다. 별도 로컬 MCP 서버나 데스크톱 확장 파일을 설치할 필요가 없습니다.

## Google Antigravity CLI (agy)

```sh
agy plugin install https://github.com/sangwookp9591/iron-plugin
```

`agy plugin list`에서 설치 상태를 확인한 뒤 새 대화를 여세요.

## 첫 사용

> korean-unslop을 사용해 “금번 회의를 통해 프로젝트 추진 방향에 대한 논의를 진행했습니다”를 짧은 팀 공지로 다듬어 줘.

> model-routing으로 이번 작업을 조사, 구현, 검증으로 나누고 이 환경에서 선택 가능한 모델을 추천해 줘.

> game-studio로 설원 레이싱 예제를 새 작업 폴더에 복사해서 실행해 줘. 직진만 했을 때와 제대로 조향했을 때 점수를 비교해 줘.

게임 실행은 Godot 4.x가 설치된 환경에서 가능합니다. 문체 분석과 PPTX 편집 스크립트에는 Python 3.10 이상을 권장합니다. 모델 접근 권한, Blender, Cheetah, MCP 서버는 별도로 준비하세요. 기존에 같은 이름의 개인 스킬을 등록했다면 중복을 피하도록 필요한 버전만 활성화하세요.

## 개별 설치 및 출처

한 스킬만 쓰려면 `skills/` 아래 해당 폴더 전체를 프로젝트의 `.agents/skills/`로 복사하세요. 이전 버전에서 저장소 루트에 있던 세 폴더를 `skills/` 아래로 옮겼습니다.

[model-routing과 korean-unslop 원본](https://github.com/sangwookp9591/aing-plugins/tree/4210909080f375035a409e162ace50e8abeb40f9/plugins/aing/skills)의 MIT 라이선스는 각 폴더에 보존했습니다.

[Codex 패키징](https://developers.openai.com/plugins/build/plugins) · [Claude Code 설치](https://code.claude.com/docs/en/plugins/install) · [Claude Desktop 설치](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) · [Antigravity 설치](https://antigravity.google/docs/plugins/)
