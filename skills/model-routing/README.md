# Model Routing

구독의 남은 사용량과 갱신일, 작업 수준에 맞춰 단계마다 모델, 추론 강도(effort), 실행 위치를 정하고 그 이유를 기록합니다. [Iron 설치 안내](../../README.md) · [스킬 본문](SKILL.md)

## 사용 예시

> model-routing으로 게임 프로젝트의 문서 조사, 구현, 테스트를 나눠 줘. 지금 남은 사용량에 맞춰 줘.

> 지난 2주 동안 모델 배치가 적절했는지 보고, 고칠 게 있으면 제안해 줘.

## 처음 설정

처음 사용할 때 한 번, 설치된 Claude Code, Codex, Antigravity의 구독을 감지해 보여 주고 아래를 물어 `~/.model-routing`에 저장합니다.

- 사용할 구독과 회사별 코드 전송 허용 여부
- 다른 CLI 실행, worktree 생성, 배치 로그 기록 허용 여부

배포나 삭제 같은 작업, 추가 요금, Fable 사용은 설정과 관계없이 매번 승인받습니다. 자세한 절차는 [처음 설정](references/setup.md)에 있습니다.

## 기록 보기

- **Claude Code:** `/routing`을 입력하면 구독별 사용량과 갱신일, 배치 이유, 점검 결과가 패널에 나옵니다.
- **다른 앱:** 에이전트에게 배치 기록을 보여 달라고 요청하세요.

기록은 이 컴퓨터에만 저장되며 코드와 프롬프트는 포함하지 않습니다. 형식과 해석은 [배치 로그](references/logging.md)를 참고하세요.

## 적용 기준

- 대상은 Claude, OpenAI, Gemini 모델입니다. Fable은 승인받은 경우에만 사용합니다.
- 사용량 확인과 기록에는 Python 3.9 이상이 필요합니다.
- 자료에 적힌 모델과 가격은 작성 시점의 참고 정보입니다. 실제 실행 전 현재 제공 여부와 비용을 확인하세요.
- 설치만으로 별도 구독이나 API 권한이 생기지 않습니다.
- 원본은 [model-routing 저장소](https://github.com/sangwookp9591/model-routing)입니다. 규칙은 원본에서 먼저 고치고 여기에 맞춥니다.

[실행 환경](references/environments.md) · [하네스](references/harnesses.md) · [모델 비교](references/models.md) · [작업 배치](references/placement.md) · [비용 기준](references/plans.md) · [출처](references/sources.md) · [라이선스](LICENSE)
