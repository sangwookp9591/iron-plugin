# 출처와 해석

2026-12-30에 정리한 조사 문서 두 개(보리스의 업무 방식, 사용자 프롬프트와의 비교)를 바탕으로 만들었다. 보리스 체르니나 Anthropic이 만들거나 승인한 스킬이 아니다. 2027-03-30 이후에는 원문을 다시 확인한다.

| 스킬의 규칙 | 근거 | 구분 |
| --- | --- | --- |
| 목표, 측정 방법, 끈기를 주고 방법은 덜 지시 | [X: 목표](https://x.com/bcherny/status/2109027327569203687), [X: 결과 중심](https://x.com/bcherny/status/2135821793848156191) | 본인 |
| 스스로 확인할 방법 제공, 끝까지 시험해 `verify`에 기록 | [X: 확인](https://x.com/bcherny/status/2135821789733499201), [X: verify](https://x.com/bcherny/status/2135848839303327922) | 본인 |
| 계획 승인 없이 시작, 에이전트 구성은 Claude가 결정 | [대담 1시간 9분경](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4145s), [X: 구성](https://x.com/bcherny/status/2135829829660647748) | 본인 |
| 바뀐 부분을 끝까지 시험하고 예외 상황까지 찾기 | [X: 예외 상황](https://x.com/bcherny/status/2135853371508814317) | 본인 |
| 수치로 최적화, 반복 관리 예약 | [X: 수치](https://x.com/bcherny/status/2135821801209184764), [X: 예약](https://x.com/bcherny/status/2135821792099041602) | 본인 |
| 원칙 문서, 지침 줄이기 | [X: 원칙](https://x.com/bcherny/status/2135821797371326959), [X: 지침](https://x.com/bcherny/status/2135852965693190250) | 본인 |
| 세 번 실패하면 사람 호출 | [검증 방식](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | 팀 |
| 위험도별 승인 인원 | [코드 리뷰 방식](https://claude.dev/blog/solving-code-review-at-anthropic/) | 팀 |
| auto mode가 위험한 명령의 약 11%를 놓침 | [모범 사례 개정판](https://claude.dev/blog/rethinking-claude-code-best-practices/) | 팀 자체 실험 |
| 권한 규칙 문법과 한계 | [Claude Code 권한](https://code.claude.com/docs/en/permissions) | 공식 문서 |
| 클라우드 스레드에 적용되지 않는 설정, 사용량 | [Projects](https://code.claude.com/docs/en/claude-projects) | 공식 문서 |
| 판단이 필요 없는 반복은 코드로 예약 | [Nate Herk](https://www.youtube.com/watch?v=vtI-k9Zt_LI) | 제3자 해설 |
| 자주 보이는 신호 표와 채팅 예시 | 한 사용자의 한국어 지시를 보리스의 공개 예시와 비교 | 개인 분석. 일반화한 통계가 아님 |
| 요청을 고쳐 보여 주기, 캐묻기, 습관 코칭, 멈출 조건과 건드리지 않을 것, 높은 위험도의 구체적 예, 일부러 버그 넣기, 되돌릴 수 없는 일의 사전 확인 | 없음 | 이 스킬이 추가 |

## 그대로 따라 하지 않은 것

- 보리스는 거의 모든 작업을 클라우드에서 돌리고 수백 개 이상의 에이전트를 쓴다고 말한다. 비용과 사내 검사 환경이 다르므로 이 스킬은 실행 위치나 동시 작업 수를 정하지 않는다.
- 자동 승인과 병합 사례가 있지만 팀 기준에서는 보통 이상의 변경에 사람이 필요하다. 이 스킬은 팀 기준을 따른다.
- 본인은 맞춤 `CLAUDE.md`를 쓰지 않는다고 했지만 팀은 짧게 유지하며 쓴다. 이 스킬은 기존 지침을 따르고, 줄일 때는 사용자에게 확인한다.
- 생산성 효과는 당사자와 회사의 설명이다. 독립적으로 검증한 자료는 찾지 못했다.
