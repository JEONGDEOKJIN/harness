# PRD Draft — Round 1 종료 시점

> 본 draft는 Round 1 wiki/graph 합성 결과의 11개 표준 섹션 골격. R2 ~ R4 진행 중 갱신됨.

## 1. Context

- PRJ: GM(Growth Marketing) 광고 보고서 자동화 (PRJ-GM-팀장님 광고 보고서 자동화-260527)
- TSK (phase2): 슬랙으로 받을 수 있게 하기 (선행 페이즈)
- NOT (현재): 슬랙 말고 다른 채널은 없나 — 본 PRD는 phase2의 대안 채널 탐색 이데이션
- 입력 아이디어: "팀장님이 '어딘가'에서 '주간 보고서 보내줘' → 다운로드"

**!CONTRADICTION C1**: phase2 이름("슬랙으로 받기")과 본 NOT 주제("슬랙 말고")가 충돌 — CEO 잠정안: Slack을 failover 2순위로 강등.

## 2. Background / Problem Statement

[Round 1 시점 추정]
- 팀장이 매주 광고 성과 리포트를 받기 위해 여러 협업 도구를 오가는 비효율
- phase1에서 Slack 경로 검토되었으나(상태 불명) 다른 채널 대안 탐색 필요
- "어딘가"라는 모호함 자체가 사용자가 명확한 사용 컨텍스트를 갖고 있지 않다는 신호 가능성 (Devil 플래깅)

## 3. Goals

- **G1.** 팀장 1인 셀프서비스 보고서 수신 성공률 ≥ 95% (KPI-1)
- **G2.** 팀장 인지 부담 0 — 자연어만으로 트리거, 학습시간 0분 (KPI-3)
- **G3.** 운영자 유지보수 비용 ≤ 월 30분 (KPI-5)
- **G4.** Slack 대비 "선정 우월성" 입증 — KPI-7 채점표 기반 의사결정 (자기 부정 가능)

**Vision 매핑 (CEO V1)**: 자연어 + 그들이 이미 머무는 곳 — 조직 데이터 인터페이스의 첫 단계
**[[wiki/visions/vision-natural-language-data-interface]]** 참조

## 4. Functional Requirements

> god-node 중심 골격. R2~R4에서 정량 보완.

### FR-1. KPI-7 채널 채점표 (god-node, degree 8)
- 5축 (R1 PM 초안): 트리거 자연도 / 인증 신뢰도 / 파일 전달 품질 / 운영 비용 / 확장성
- CEO 권고 추가 2축 (R2 확정 예정): phase 3 에이전트 상주 적합성 / 데이터 페치 모듈화
- 각 축 1~5점, **합계 ≥ Slack +3점인 채널**이 1개 이상 존재해야 채택, 없으면 Slack 채택

### FR-2. 트리거 인식 메커니즘
- **Notion API**: 코멘트/DB row 폴링 (공식 webhook은 enterprise plan만 — 검증 필요)
- **Discord API**: Slash Command + WebSocket gateway 푸시
- v1 정책: 슬래시 명령/키워드 화이트리스트 (자연어 NLU는 v2) — **!CONTRADICTION C3**: G2(인지부담 0)과 긴장

### FR-3. 인증/권한
- "팀장만" 권한 검증 최소 설계
- Notion: integration token + 페이지 share / Discord: bot token + snowflake 매핑
- 사용자ID → 사내 신원 매핑 테이블 필요

### FR-4. 파일 전달
- 1순위 .xlsx (임원 보고용) / 2순위 .pdf (모바일 미리보기)
- presigned URL 표준화 (TTL ≤ 1h) — 첨부 한계 우회 (Notion 5MB / Discord 25-100MB)
- 요청 채널 == 회신 채널 원칙

### FR-5. 채널 인터페이스 (Channel Adapter)
- plug-in 인터페이스 추상화 — 단 leaky abstraction 위험 (Devil #4)
- v1 = 단일 채널 PoC 후 결정 (multi-channel 동시 지원 reject)

## 5. Non-Functional Requirements

| 항목 | 요구치 |
|---|---|
| 응답시간 | trigger ack p95 < 3s, 리포트 전달 p95 < 120s |
| 가용성 | 업무시간(평일 09~19시 KST) 99.5% |
| 보안 | presigned URL TTL ≤ 1h / Secret Manager 필수 / 채널 권한 감사 월 1회 |
| 확장성 | 동시 요청 ≤ 5 (현재) / 100 (1년 후) |
| 관찰가능성 | 단계별 로그 100% 30일 보존 |
| 비용 | 월 운영비 < 50 USD |
| **아키텍처 원칙** | 트리거 파싱 레이어 ↔ 데이터 페치 레이어 분리 (CEO Moonshot 2 지원) |

## 6. Open Questions / Open Disputes (R2 의제)

> [[wiki/decisions/r1-conditional-and-r2-agenda]] 참조

**A. 사용자 직접 확인 필요**:
- **Q1**: 회사 IT가 Slack app 설치를 차단했나? Notion integration / Discord bot은 승인 가능? → 거버넌스 god-node Risk 해소
- **Q2**: 팀장이 평일 9-18시 가장 오래 켜두는 협업 도구 1개?
- **Q3**: phase1(Slack) 결과물 현재 상태 (동작/미완/폐기 검토 중)?
- **Q4**: 팀장이 진짜로 채팅 요청을 원하나, 매주 자동 push를 원하나? (Devil Killer Question)
- **Q5**: 가공된 리포트 통상 크기/형식 (XLSX MB, 시트 수)? Notion 5MB 초과?
- **Q6**: 팀장 디스코드 계정 보유/회사 보안 정책 허용 여부?
- **Q7**: 박지현(대리 요청자) 페르소나 실재 여부 + 의제 후 역할 변화 의도?

**B. 에이전트 작업**:
- PM: KPI-7 채점표 sub-axis 6·7 추가, 1~5점 척도 정량화
- Tech: Notion webhook 공식 범위 검증 + DB 폴링 PoC 0.5d
- User: 자연어 변형 표현 샘플 5~10개 수집, Edge persona 시나리오
- Devil: pull/push 결정 최종 도전

## 7. Personas

- **Persona A — 김성훈 팀장** (요청자·수신자 핵심) [추정]
- **Persona B — 박지현 마케터** (대리 요청자, 셀프서비스로 소멸 위험) [추정]
- **Persona C — 이상민 임원** (간접 수혜자, 일관성 핵심) [추정]
- **Edge — 정복례 어시스턴트** (비숙련 모바일, 시스템 견고성 시금석) [추정]

[[wiki/concepts/persona-team-lead]] / [[wiki/concepts/personas-secondary]]

## 8. User Stories

- (US-1) 출근길 모바일 노션 코멘트로 "주간 보고서 보내줘" → 5분 내 .xlsx 첨부 회신
- (US-2) 정확 명령어 외울 필요 없는 자연어 변형 인식
- (US-3) 마케터 대리 요청 (동일 채널, 자기 권한으로)
- (US-4) 임원 일관성 (매주 같은 형식·시점) — pull 즉시성 vs push 정기성 긴장
- (US-5) Edge persona 권한 부족 시 자동 권한 요청 메시지
- (US-6) 봇 다운 시 phase1 Slack failover 폴백

## 9. Success Metrics / KPIs

- KPI-1: 5분 내 리포트 수신 ≥ 95% (4주 관찰, n ≥ 12)
- KPI-2: 재요청 발생률 ≤ 5%
- KPI-3: 학습 시간 = 0분
- KPI-4: 팀장 NPS ≥ +30
- KPI-5: 수동 개입 ≤ 1회/월
- KPI-6: 첫 30일 비용 ≤ 월 ₩10,000
- KPI-7: 채점표 합계 ≥ Slack +3점 채널 존재

## 10. Risks

| ID | 리스크 | 우선순위 | 완화 |
|---|---|---|---|
| R1 | Notion 실시간 봇 한계 (god-node candidate) | 1 H/H | 모호 — DB 폴링 또는 enterprise plan |
| R2 | 거버넌스·컴플라이언스 (god-node) | 2 M/H | 명확 — R2 Q1로 1차 해소 |
| R3 | Scope creep + Pull vs Push | 3 H/H | 명확 — Out of Scope 선언 + 인터뷰 |
| R4 | NLU 정확도 낙관 | 4 M/M | 모호 — v1 키워드 한정 |
| R5 | 단일 사용자 의존 | 5 L/M | 명확 — 매핑 테이블 다인화 |

## 11. Out of Scope / Roadmap

**Out of Scope (v1)**:
- 광고 데이터 가공 로직 (TSK-phase2 본 구현)
- 자동 스케줄링 (W2 — pull only)
- NLU 의도 분류 고도화
- 다중 채널 동시 지원
- 모바일 앱 별도 개발

**Roadmap (post-v1)**:
- **Phase 3** — 채널 상주 분석 에이전트 (CEO Moonshot 1): "CTR 떨어진 이유는?" 양방향 대화
- **Phase 4** — 횡적 보고서 확장 (CEO Moonshot 2): 광고 → 영업 → 인사 → 재무

## 12. Decisions Log

- **D-R1** (Round 1): 5/5 conditional → 미통과 → R2 의제 강제 인계
  - [[wiki/decisions/r1-conditional-and-r2-agenda]]
- (D-R2 ~ D-R4 추가 예정)

---

**Status**: Round 1 완료, R2 진입 전. 본 draft는 R2 시작 시 갱신.
