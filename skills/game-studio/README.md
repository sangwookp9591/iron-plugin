# Game Studio

게임을 처음 만드는 사람을 위한 Godot 개발 스킬입니다. 에이전트가 아이디어를 한 판의 규칙으로 정리하고, 직접 실행 가능한 부분을 구현한 다음, 같은 조건에서 수정 전후를 비교합니다.

## 1. 설치와 준비

[Iron 설치 안내](../../README.md)에서 앱에 맞는 방법을 선택하세요. Iron을 이미 설치했다면 별도 설치 없이 사용할 수 있습니다. Claude Code에서는 `/iron:game-studio`, Codex에서는 `$game-studio`로 시작하세요. 다른 앱에서는 요청에 game-studio를 명시하세요.

예제 실행에는 Godot이 필요합니다. 로컬 파일을 실행할 수 없는 환경에서는 [예제 폴더](assets/frost)를 내려받아 Godot에서 직접 여세요.

## 2. 처음 한 판

> $game-studio 처음이야. 빈 폴더에 설원 레이싱 예제를 복사해서 실행하고 어떻게 조작하는지 알려줘. 내가 한 판 해본 뒤 난이도를 바꿀 수 있도록 해줘.

직접 해보려면 [Godot](https://godotengine.org/download/) 표준판에서 [project.godot](assets/frost/project.godot)을 가져오고 F5를 누르세요. Godot 4.8에서 자동 검사를 실행했습니다. 차량은 자동으로 전진합니다. 좌우 방향키로 **차량 중심**을 주황 깃발 사이에 맞추세요. 7개를 지나면 종료되고 R로 다시 시작합니다. 이 예제는 데스크톱 키보드용입니다.

## 3. 첫 실험

[params.gd](assets/frost/params.gd)의 WIDTH를 5에서 6으로 바꾸고 다시 실행하세요. 게이트 중심이 좌우 3m 지점이고 경계선도 통과로 인정해서, 폭이 6m이면 직진만 해도 만점입니다. 난이도를 낮추면서 조향은 유지하려면 WIDTH를 5로 복원하고 SPEED를 14에서 10으로 바꿔보세요.

터미널에서 이 폴더를 열고 아래 명령으로 규칙을 검사할 수 있습니다.

```sh
godot --headless --path assets/frost --quit-after 120 -- --test
```

기본값에서는 `RALLY_OK score=7 straight=0`과 종료 코드 0을 함께 확인하세요. 자동 검사는 화면 품질, 실제 키 입력, 재미, 네트워크를 평가하지 않습니다.

## 4. 내 게임 만들기

> $game-studio 마우스 하나로 조작하는 2D 해저 탐험 게임을 만들어줘. 산소를 관리하며 보석 하나를 가져오는 1분짜리 코스부터 만들고 성공, 실패, 재시작을 확인해줘.

[스킬 본문](SKILL.md) · [처음 시작하기](references/first-game.md) · [기획](references/plan.md) · [게임 규칙](references/runtime.md) · [화면 방식](references/look.md) · [캐릭터 만들기](references/character.md) · [동작 만들기](references/animation.md) · [그래픽과 연출](references/art.md) · [검증](references/check.md) · [선택 도구](references/integrations.md)

30개 역할을 필요에 따라 선택하는 단일 스킬입니다. 예제는 Godot만 필요합니다. Python 3.10 이상은 프로젝트 탐색용이며 Blender, Obsidian, Cheetah는 선택 사항입니다. 온라인 게임과 외부 MCP 서버는 이 예제에 포함되지 않습니다.
