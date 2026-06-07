---
title: R3 — Scope Creep + Pull vs Push 모델 충돌
category: risk
created_round: 1
last_updated_round: 1
status: active
severity: H/H
mitigation: 명확 (Out of Scope 선언 + 사용자 인터뷰)
priority: 3
---

# R3 — Scope Creep + Pull vs Push 모델 충돌

## Summary

Devil이 의제 정의 자체에 박은 두 개의 본질적 의문이 통합된 리스크. (1) "raw → 가공" 파이프라인이 채널 인터페이스 PRD로 끌려들어오는 scope creep. (2) "주간 보고서" 정기성 ↔ "보내줘" on-demand의 모델 충돌. 둘 다 해결 안 되면 [[wiki/contradictions]] C2가 R2 이후도 미해소.

## Details

### Scope Creep (Devil #5)

- 의제 컨텍스트가 "raw → 가공된 광고 리포트"를 적어두면서 경계를 흐림.
- "raw → 가공"은 별도 데이터 파이프라인/리포팅 엔진 프로젝트.
- **Out of Scope 명시 항목 (Devil)**:
  - raw 광고 데이터 수집·정제·집계 파이프라인
  - 보고서 가공 로직(차트, 인사이트 자동 추출)
  - 다국적 광고 플랫폼 통합
  - 권한 관리 시스템 (팀장 외)
  - NLU 의도 분류 고도화 — v1은 정확 키워드 1~2개만
  - 채널 N개 동시 지원 — v1은 단일 채널 PoC

### Pull vs Push 모델 (Devil #1·Killer Question)

- **의제**: 자연어 요청 → 응답 = pull
- **본질**: "주간"이라는 정기성 = scheduled push가 BI 표준
- 위험:
  - 팀장이 요청을 잊을 수 있음
  - 봇 응답 지연 매번 감수
  - 채팅 로그 노이즈화
- **Killer Question**: "팀장 본인은 진짜로 채팅 요청을 원하는가, 아니면 매주 정해진 시간에 자동 push를 원하는가? 그 답은 인터뷰 근거인가 추측인가?"
- CEO 입장: pull = "능동적 대화 비전"과 정합. push는 비전 약화 버전.
- PM 입장: W2 ("요청 기반 pull")로 명시 한정.
- Devil 입장: "5분짜리 사용자 인터뷰 1회가 N라운드 토론보다 가치 있을 수 있다."

### Multi-channel 추상화의 위험 (Devil #4)

- Slack은 RTM/Events API + Slash command
- Notion은 공식 실시간 봇 채팅 API 없음
- Discord는 게이밍 컨텍스트 + 보안 정책 충돌
- **채널 추상화 = leaky abstraction**
- Tech도 동의: "ChannelAdapter 인터페이스로 N개 채널 추상화 OOP 자위는 v1 금지"
- 절충: **v1 = 단일 채널 PoC 후 결정**

## R2 액션 (해소 조건)

- **OQ-1 (Devil)**: 사용자 인터뷰 1회로 "on-demand vs push" 결정 — R2 안에 처리
- **OQ-2 (Devil)**: v1 채널을 1개로 좁힘 — R2 핵심 결정
- 위 두 조건이 R2에서 충족 안 되면 **R3는 reject 전환 신호**

## Sources

- rounds/round-1-devil.md (전체)
- rounds/round-1-pm.md (W2 한정, MoSCoW)
- rounds/round-1-tech.md (추상화 경계 동의)
- rounds/round-1-ceo.md (pull 비전 정합)

## Related

- [[wiki/concepts/moscow-priorities]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/contradictions]]
- [[wiki/decisions/r1-conditional-and-r2-agenda]]

## History

- Round 1: Devil 통합 플래깅; Pull 입장 (CEO/PM/User); 절충 (Tech)
