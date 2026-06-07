# Wiki Contradictions

## !CONTRADICTION C1: phase2 이름 vs NOT 주제

- **Round 1, Devil (선제 플래깅):** phase2 이름 = "슬랙으로 받을 수 있게 하기". 그런데 본 NOT-아이데이션 주제 = "슬랙 말고 다른 채널". 둘 중 하나는 상위 계획 재구성 필요.
  - Source: rounds/round-1-devil.md
- **Round 1, CEO 잠정 답안:** "Slack을 버리지 않는다. 추가한다. 단, 1순위 채널은 팀장이 가장 자주 머무는 곳으로 재선정." phase1 Slack은 failover 2순위로 강등되어 자산으로 남음.
  - Source: rounds/round-1-ceo.md
- **Round 2, 사용자 직접 답변 (Moderator 인터럽트):** phase1 = "시작 안 함 / 구상만 되었음". 단, HANDOFF.md 검토 결과 사실은 **계획·매핑·RULE 4개·실행 시퀀스가 모두 확정된 상태로 raw 수신 대기**. phase1 ≠ "Slack 받기 구현"이며, phase1 = **Python 가공 스크립트**, phase2 = **채팅 채널 인터페이스**로 명확히 분리됨.
  - Source: 사용자 응답 + 검증: phase1 폴더의 HANDOFF.md 168행 + FINALRESULT-6 파일(151KB)
- **Status:** **resolved (Round 2 Moderator)**: phase 이름은 명목적. 본 NOT은 phase1과 무관하게 **단일 1순위 채널 선정** 진행. CEO의 "failover 2순위" 안은 명목 의미 없음(Slack 자체도 미구현) → 폐기.
- **Pages affected:** [[wiki/concepts/moscow-priorities]], [[wiki/decisions/r1-conditional-and-r2-agenda]], [[wiki/visions/vision-natural-language-data-interface]]

## !CONTRADICTION C2: 정기성 vs On-demand 모델

- **Round 1, Devil (Killer Question):** "주간 보고서"의 정기성은 본질적으로 **scheduled push** 모델. 그러나 "보내줘"는 **on-demand pull** 모델. 두 모델이 한 PRD에 공존하면 사용 패턴이 깨진다.
  - Source: rounds/round-1-devil.md
- **Round 1, PM 입장:** MoSCoW W2 = "요청 기반 pull 모델 한정" 명시. 자동 스케줄링 제외.
  - Source: rounds/round-1-pm.md
- **Round 1, CEO 입장:** "임원이 묻고 데이터가 답한다"가 비전 핵심. 정해진 시간 일방 발송 = 비전 약화. pull 채택.
  - Source: rounds/round-1-ceo.md
- **Round 1, Devil 재반박:** pull/push 결정은 **인터뷰 1회로 검증 가능**. 추측 기반 결정 거부.
  - Source: rounds/round-1-devil.md
- **Round 2, 사용자 직접 답변 (Moderator 인터럽트):** "On-demand pull (팀장이 원할 때 자연어로 요청)" 채택.
  - Source: Moderator AskUserQuestion Q4 응답 (2026-05-27)
- **Status:** **resolved (Round 2)**: pull-only 모델 확정. push는 reject. PM W2("요청 기반 pull"), CEO Vision("능동적 대화"), User Story와 모두 정합. Devil의 인터뷰 1회 권고가 실현됨.
- **Pages affected:** [[wiki/concepts/moscow-priorities]], [[wiki/risks/risk-scope-creep-and-pull-vs-push]], [[wiki/visions/vision-natural-language-data-interface]]

## !CONTRADICTION C4: "개발 공수 최소" 사용자 답변 vs "슬랙 말고" 원 입력

- **Round 2, Devil 플래깅:** 사용자가 R2 시작 전 "개발 공수가 가장 적게 드는 걸 추천해줘"라고 답했다. Tech R2 견적 결과 **Slack(2.5d)이 1순위**. User R2도 3자 비교 시 Slack 1순위. 그러나 **본 NOT의 원 입력은 "슬랙 말고"**. 두 명령이 충돌.
  - Source: rounds/round-2-devil.md A섹션, rounds/round-2-tech.md 견적표, rounds/round-2-user.md E섹션
- **Status:** **unresolved (R3 진입 전 사용자 직접 확인 필수)** — 다음 3분기 중 사용자 선택:
  - (a) Slack 제외 유지 → Discord 1순위 (Notion 4.5d, 비추) — "슬랙 말고" 원칙 고수
  - (b) Slack 재허용 → Slack 1순위 (2.5d) — "개발 공수 최소" 신 입력 우선, NOT 주제 재해석
  - (c) Slack 우선 PoC, 차 우선순위로 다른 채널 점진 추가 → 하이브리드
- **Pages affected:** [[wiki/decisions/r2-user-clarifications]], [[wiki/entities/notion-api]], [[wiki/entities/discord-api]], [[wiki/concepts/kpi-channel-scorecard]]

## !CONTRADICTION C3 (잠재): 자연어 자유도 vs 정확도

- **Round 1, CEO:** G2(인지부담 0, 자연어만으로) 절대 약화 불가
  - Source: rounds/round-1-ceo.md
- **Round 1, Tech:** v1 = 슬래시 명령/키워드 매칭 한정. 자연어 NLU는 v2.
  - Source: rounds/round-1-tech.md
- **Round 1, Devil:** "팀장이 자연어 요청을 잘 표현할 거다"는 가정 위험. NLU 정확도 낙관 금지.
  - Source: rounds/round-1-devil.md
- **Status:** monitoring (active disagreement, not yet a blocker) — R2 User의 자연어 변형 샘플 5~10개 수집 후 재평가
- **Pages affected:** [[wiki/concepts/ux-design-principles]]
