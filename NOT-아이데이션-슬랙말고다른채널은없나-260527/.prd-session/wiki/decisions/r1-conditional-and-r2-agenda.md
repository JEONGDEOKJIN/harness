---
title: D-R1 — Round 1 합의 결과 (conditional) + R2 의제 인계
category: decision
created_round: 1
last_updated_round: 1
status: active
---

# D-R1 — Round 1 Conditional 합의 + R2 의제 인계

## Summary

5명 전원 conditional 투표 → 합의 미통과 (5/5 conditional은 "5/5 agree OR 4/5 agree + 1 conditional" 정족수 미충족). R2에 의제 강제 인계. **모든 conditional의 공통 키: 외부 검증 또는 사용자 직접 확인이 필요한 가설**.

## Details

### Round 1 투표 결과

| Agent | Vote | Rationale 핵심 |
|---|---|---|
| PM | conditional | KPI-7 채점표 정량화 R2 완성 조건 |
| Tech | conditional | Notion webhook 공식 확인 / Slack 배제 이유 확인 / phase2 자산 인벤토리 |
| User | conditional | 페르소나 검증 / 엣지 접근성 / 자연어 범위 |
| Devil | conditional | OQ-1 pull vs push + OQ-2 v1 단일 채널 (둘 다 R2 안에 처리, 미해소 시 R3 reject) |
| CEO | conditional | sub-axis 6·7 (에이전트 상주 / 데이터 모듈화) KPI-7 추가 |

### R2 의제 (강제 인계 항목)

**A. 사용자 직접 확인 항목** (Moderator → 사용자 질문)
- Q1: 회사 IT가 Slack app 설치를 차단했나? Notion integration / Discord bot은 승인 가능한가? — [[wiki/risks/risk-governance-and-compliance]]
- Q2: 팀장이 평일 9-18시 가장 오래 켜두는 협업 도구 1개?
- Q3: phase1(Slack) 결과물 현재 상태 (동작 / 미완 / 폐기 검토 중)?
- Q4: 팀장이 진짜로 채팅 요청을 원하나, 매주 정해진 시간 자동 push를 원하나? (Devil Killer Question)
- Q5: 가공된 리포트의 통상 크기·형식 (XLSX MB 단위·시트 수)? Notion 5MB 한계 초과 여부?
- Q6: 팀장의 디스코드 계정 보유/회사 보안 정책 허용 여부?
- Q7: 박지현(대리 요청자) 페르소나의 실재 여부 + 본 의제 후 역할 변화 의도?

**B. 에이전트 작업 항목**
- **PM**: KPI-7 채점표에 sub-axis 6·7 추가, 1~5점 채점 기준 정량화 (5점 만점 정의)
- **Tech**: Notion webhook 공식 지원 범위 검증 (changelog/docs 확인) + DB 폴링 PoC 스파이크 0.5d 권고
- **User**: 자연어 변형 표현 샘플 5~10개 수집, Edge persona 접근성 시나리오 점검
- **Devil**: Q4 답변에 따른 pull/push 모델 최종 도전 + multi-channel 추상화 명시 거부

**C. 모순 해소 항목** ([[wiki/contradictions]])
- C1: phase2 이름(슬랙) ↔ NOT 주제(슬랙 말고) — CEO 권고 "Slack을 failover 2순위로 강등, 폐기 아님" 채택 검토
- C2: 주간(정기) vs 보내줘(on-demand) — Q4 결과에 종속

### Vetoed 변경 사항

- CEO 거부 신호: "슬래시 명령 강제"로 G2(인지부담 0) 약화 = 비전 위배 → R2에서 v1 슬래시 절충 제안이 들어와도 CEO 거부 예약
- Devil 거부 신호: vanity metric ("채널 지원 수")을 KPI에 넣는 시도 거부

### Sources

- rounds/round-1-pm.md
- rounds/round-1-tech.md
- rounds/round-1-user.md
- rounds/round-1-devil.md
- rounds/round-1-ceo.md

### Related

- [[wiki/contradictions]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/risks/risk-notion-realtime-gap]]
- [[wiki/risks/risk-governance-and-compliance]]
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]]

## History

- Round 1: conditional 합의 미통과; R2 의제 강제 인계 결정
