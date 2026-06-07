---
title: R1 — Notion 실시간 봇 채팅 기술적 한계
category: risk
created_round: 1
last_updated_round: 1
status: active
severity: H/H
mitigation: 모호
priority: 1
---

# R1 — Notion 실시간 봇 채팅 기술적 한계

## Summary

Devil's Advocate가 가장 시급(우선순위 1)으로 플래깅한 H/H 리스크 중 **유일하게 완화안이 "모호"한 항목**. Notion은 공식 RTM/실시간 봇 채팅 API가 없고, 코멘트 polling은 latency 30s+, API rate limit 3 req/sec 제약. 이 리스크가 [[wiki/entities/notion-api]] 채택의 정당성을 흔든다.

## Details

### 영향

- 트리거 latency 최대 5분 (Tech R1)
- Polling rate limit 도달 시 false negative
- "5초 ACK + 30초 회신" UX 원칙 ([[wiki/concepts/ux-design-principles]]) 달성 어려움

### 완화 시도 (Tech R1)

1. **Notion 페이지 코멘트 → DB row 추가로 트리거 변경**: DB 폴링이 더 효율적
2. **Enterprise plan webhook**: 비용·검증 필요
3. **Push 모델로 우회**: 자동 스케줄링으로 전환하면 의제 자체가 무의미해짐 (Devil C2 모순 발생) → [[wiki/contradictions]] C2 참조

### 왜 "완화 모호"인가

- 1·2는 비용/UX 트레이드오프가 있고 실측 PoC 없이 결정 어려움.
- 3은 [[wiki/concepts/moscow-priorities]] W2 ("요청 기반 pull 한정")와 정면충돌.
- Devil 판단: "이것만으로도 conditional 또는 reject 신호."

## R2 액션 (해소 조건)

- **Tech**: Notion webhook 공식 지원 범위 확인 + DB 폴링 PoC 스파이크 0.5d 권고.
- **PM**: KPI-1 (5분 응답 95%)이 이 latency로도 달성 가능한지 채점.
- **사용자에게 직접 질문**: "팀장님이 Notion에서 코멘트 답변을 30초~5분 기다리는 게 괜찮은가?"

## Sources

- rounds/round-1-tech.md R1 (Notion webhook 부재)
- rounds/round-1-devil.md (우선순위 1, H/H, 완화 모호)
- rounds/round-1-user.md (5초 ACK NFR 충족 우려)

## Related

- [[wiki/entities/notion-api]]
- [[wiki/concepts/ux-design-principles]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/contradictions]] (C2 — pull vs push)

## History

- Round 1: 플래깅 (Tech R1); 우선순위 1 H/H 모호 (Devil); UX 우려 보강 (User)
