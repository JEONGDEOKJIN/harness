# PRD — 팀장님 주간 광고 보고서 채널 (슬랙 외) 이데이션 결과

> **PARA**: PRJ-GM-팀장님 광고 보고서 자동화-260527 / TSK-phase2-슬랙으로받을수있게하기 / NOT-아이데이션-슬랙말고다른채널은없나-260527
> **작성일**: 2026-05-27 / **세션**: PRD MAS 4-round 다운그레이드 (R1·R2 + Gates 1·2 통과, R3·R4 사용자 결정으로 생략)
> **본 문서는 최종 합의된 결정 + 잔존 Open Questions를 솔직히 기록한 이데이션 결과**

---

## 1. Context

**입력 아이디어 (원문)**: "팀장님이 '어딘가'에서 '주간 보고서 보내줘'라고 하면, 다운로드 받게 하고 싶어. 다른 곳을 보니, '슬랙'에 메시지를 보내면 받을 수 있게 되던데, '슬랙' 말고, 노션이나, 소통 방식으로 요청할 수 있는게 없을까?"

**PARA 위치 및 의의**:
- PRJ-GM-팀장님 광고 보고서 자동화 (GM = Growth Marketing 추정) — 광고 raw data → FINAL XLSX 자동 생성 프로젝트
- **TSK-phase1** = Python 가공 스크립트 (별도 작업; HANDOFF.md에 계획 완료, raw 수신 대기 상태)
- **TSK-phase2** = 채팅 채널 인터페이스 = **본 PRD의 범위**
- **NOT (현재)** = phase2 채널 선정 이데이션. 본 결과로 phase2 본 구현 방향이 결정됨.

**Phase 분리 명확화**:
- phase1 (가공) ↔ phase2 (채널 인터페이스) **두 페이즈는 독립**. 본 PRD는 phase1 산출물(FINAL XLSX 151KB)을 트리거·전달하는 채널만 다룸.

---

## 2. Background / Problem Statement

팀장(Persona A — 추정 GM팀장)이 매주(또는 임의 주기) 광고 성과 리포트를 받기 위해 raw 데이터 수집·가공·전달의 수동 작업을 거치고 있음. **본 NOT의 문제**: phase2의 채널 인터페이스로 어느 채널을 선택할 것인가?

원 입력의 가정: "슬랙 말고 다른 채널" — 노션·디스코드 등 대안 탐색.

Round 1·2 토론 결과 발견된 **본질적 분기 (C4)**:
- Tech 정량 견적 / User UX 비교 / PM KPI-7 채점 모두에서 **Slack이 1순위**로 도출됨 (개발 공수 2.5d, 모든 sub-axis 최고점).
- 그러나 사용자는 본 NOT 입력의 의도("슬랙 말고")를 고수 → **Discord 1순위로 phase2 진행** 결정.
- **이 결정은 정량 분석에 반하는 솔직한 기록**임. 비표면적 제약(회사 정책·팀 문화·과거 경험 등)이 있을 가능성 인지.

---

## 3. Goals

### G1. 팀장 1인 셀프서비스 보고서 수신
- **KPI-1**: "주간 보고서 보내줘" 자연어 발화 → 5분 이내 .xlsx 수신 = **≥ 95%** (4주 관찰, n ≥ 12 발화)
- **KPI-2**: 재요청(failover) 발생률 ≤ 5%

### G2. 팀장 인지 부담 0 (학습 없음)
- **KPI-3**: 신규 명령어/슬래시/매크로 학습 시간 = **0분** — 자연어 또는 슬래시 명령 어느 쪽이든 한 줄
- **KPI-4**: 1주 후 NPS ≥ +30

### G3. 운영자 유지보수 비용 ≤ 월 30분
- **KPI-4-1 (PM R2 신설)**: 초기 개발 공수 = **≤ 3d** (Tech 견적 기준)
- **KPI-5**: API 장애·Rate limit 등 수동 개입 ≤ 1회/월
- **KPI-6**: 첫 30일 운영비(인프라+SaaS) ≤ 월 ₩10,000

### G4. KPI-7 채점표 기반 의사결정 ("Slack +3점 미존재 → Slack 채택"의 자기부정 규칙)
- 본 PRD에서 채점 결과: **Slack 30.5점 / Discord 27.5점 / Notion 20.0점** (32.5 만점, sub-axis 4 가중치 ×1.5)
- 자기부정 규칙에 따르면 Slack 채택이 valid outcome이었음
- **사용자 결정**: Slack 채택은 NOT 입력에 위배 → **Discord 채택**. PRD는 이 결정 + 정량 결과를 모두 기록.

---

## 4. Functional Requirements

### FR-1. KPI-7 채널 채점표 (god-node degree 8, 최우선 의사결정 도구)
- **7축**: 트리거 자연도 / 인증 신뢰도 / 파일 전달 품질 / **개발+운영 공수 (×1.5)** / 확장성 / phase 3 에이전트 상주 적합성 / 데이터 페치 모듈화
- 각 축 1~5점, 5점 anchor 명시 (Round 2 PM 정량화 완료)
- **사용 결과** (32.5 만점): Slack 30.5 / Discord 27.5 / Notion 20.0

### FR-2. 채널 인터페이스 (Discord 1순위 채택)
**v1 = Discord 단일 채널**.
- **트리거**: Slash command `/주간보고서` + 봇 멘션 + 자연어 키워드 화이트리스트 (`{주간, 이번 주, 지난주, 월간, 이번 달, 보고서, 리포트, 결과, 광고, 성과}`)
- **자연어 변형 인식**: 10개 표현 샘플 (User R2 정리) — 인식 필수 7 / 모호(선택지 좁힘) 2 / Out of Scope 1
- **모호 시 응답**: "주간 보고서 / 월간 보고서 중 어느 거? 또는 '도움말'"

### FR-3. 인증 / 권한
- Discord bot token + 사용자 snowflake ID 매핑 테이블
- 길드(서버) 내 역할 기반 ACL
- "팀장만" 권한 검증 (v1 화이트리스트 단일 사용자)
- 사용자ID → 사내 신원 매핑 별도 테이블 (SSO 미연동 시 수동 등록)

### FR-4. 파일 전달
- **1순위 .xlsx** (phase1 FINALRESULT-6 = 151KB, 4시트, 수식 400개 보존) → Discord 25MB 첨부 한계 내 직접 첨부
- **2순위 .pdf** (모바일 미리보기) — phase1에서 생성 가능 시
- **보안 권고**: presigned URL 대안 미사용 (Discord 직접 첨부로 충분). 단 채널 권한 감사 월 1회 권장.
- **수식 보존 PoC** (R1-B Devil 우려): 0.5d 스파이크 권장 — Discord 첨부가 XLSX 수식을 깨지 않는지 확인

### FR-5. 백엔드 통합 (phase1 호출 인터페이스만, 가공 로직은 Out of Scope)
- Trigger 수신 → Job Queue 진입 (Cloud Tasks / Redis)
- Worker가 phase1 Python 스크립트(별도) 호출 → FINALRESULT XLSX 반환
- Channel Adapter (Discord)가 XLSX 첨부 회신
- **CEO 권고 — 데이터 페치 모듈화** (KPI-7 sub-axis 7): 트리거 파싱 레이어 ↔ 데이터 페치 레이어 분리. 향후 Notion·Slack 채택 시 어댑터만 교체 가능.

### FR-6. UX 7대 원칙 (User R2 검증)
1. **무온보딩**: 첫 시도에 무조건 작동 (Discord 채널 가입 시 봇이 샘플 회신 1회 자동 시연)
2. **요청 채널 == 회신 채널**: Discord 채널에서 요청 → 같은 채널 메시지에 첨부
3. **5초 ACK + 후속 푸시**: "보고서 생성 중… (예상 30초)" 즉시 ack
4. **파일 포맷**: .xlsx 1순위 / (.pdf 2순위는 phase1 의존)
5. **자연어 변형 인식**: 10 표현 키워드 화이트리스트
6. **실패 시 경험**: 자연어 해석 실패 → 선택지 좁힘 / 데이터 미생성 → 다음 가용 시각 안내 / 권한 부족 → 자동 권한 요청 메시지 옵션
7. **접근성 (WCAG 2.1 AA)**: 색상 단독 표기 금지, 이모지 단독 사용 금지, 모바일 우선

---

## 5. Non-Functional Requirements

| 항목 | 요구치 | 근거 |
|---|---|---|
| **응답시간** | trigger ack p95 < 3s / 리포트 전달 p95 < 120s | 인내 한계. 30초 초과 시 ack 푸시 |
| **가용성** | 업무시간(평일 09~19 KST) 99.5% | 주 1~3회 요청 빈도, 월요일 아침 피크 대비 |
| **보안** | Bot token = Secret Manager 필수 / 채널 권한 감사 월 1회 / 첨부 파일 90일 자동 삭제 권장 | 광고 ROAS·매출 = 내부 기밀 |
| **확장성** | 동시 요청 ≤ 5 (v1) / 100 (1년) | Job Queue 도입으로 수평 확장 |
| **관찰가능성** | trigger·권한·파이프라인 단계별 로그 100% 보존 30일 | 장애 추적 |
| **비용** | 운영비 < 50 USD/월 (Discord 무료, 봇 호스팅 Cloud Run 약 ~10 USD/월) | 1인 사용 단계 |
| **아키텍처 원칙** | 트리거 파싱 레이어 ↔ 데이터 페치 레이어 분리 | CEO Moonshot 2 (횡적 확장) 지원 |

---

## 6. Open Questions / Open Disputes

> **본 PRD는 미해결 항목을 숨기지 않고 솔직히 기록**.

### O1. (Devil R2 OQ-1) Slack 정량 우위에도 Discord 채택의 비표면적 사유
- 사용자가 NOT 입력("슬랙 말고")을 고수한 진짜 이유는 무엇인가?
  - 회사 Slack workspace 부재?
  - 팀 문화 (Discord/카카오워크 등 다른 채널 상주)?
  - phase2 본 구현 시 거버넌스 차단?
- **권장**: phase2 본 구현 착수 전 1줄 인터뷰로 명문화

### O2. (Devil R2 OQ-2 / R1-B) 수식 보존 PoC 결과 미실시
- FINALRESULT-6 (수식 400개)이 Discord 첨부 후 다운로드 시 무결성 보존되는가?
- **권장**: 0.5d 스파이크. 깨지면 PDF 변환 또는 다른 출력 포맷 검토.

### O3. (Devil R2 OQ-3) 광고 보고서에 개인정보 포함 여부
- phase1 Sheet4 "지원자목록" = 어드민 raw 16컬럼 (이름·연락처 포함 가능)
- Discord 미국 서버 업로드 시 개보법(국외 이전) 동의 이슈 가능
- **권장**: phase1 → phase2 인계 시점에 개인정보 필드 마스킹 정책 결정

### O4. (Devil R2 OQ-4) Discord 회사 보안 정책 / 업무 사용 적합성
- 광고 GM팀이 Discord를 업무용으로 정착시킬 의향이 있는가?
- 회사 IT가 봇 서버 운영을 허용하는가?
- **권장**: phase2 본 구현 착수 전 IT 부서 사전 협의

### O5. (Devil R2 OQ-5 / R1-E) 단일 샘플 정당화 한계
- 본 PRD는 FINALRESULT-6 (월간 보고서) 1개 샘플로 모든 채널 결정을 정당화
- 주간 보고서, 분기 보고서 등 변형 시 파일 크기·구조가 달라질 수 있음
- **권장**: phase2 본 구현 시 주간 샘플 1회 생성 후 어댑터 정합성 재검증

### O6. (User R2) Edge persona (정복례) 시나리오 검증
- Discord는 Edge persona 친화도가 가장 낮음 (3/10) — 휴가/외근 시 백업 시나리오 위험
- **권장**: Edge 시나리오는 phase2 v1에서 최소 지원 (자동 권한 요청 메시지만), 본격 대응은 phase 3 에이전트 상주에 위임

### O7. (PM R2) Slack baseline 점수 산정의 이론적 가정
- phase1 미시작이므로 Slack baseline 30.5점은 이론치
- 실제 PoC 시 Slack 견적이 더 늘어날 가능성 있음 → Discord 1순위 결정의 정당성 추가 검증 가능

### O8. (C3 monitoring 잔존) 자연어 자유도 vs NLU 정확도
- v1 = 키워드 화이트리스트 (10개) → 정확도 우선
- v2 = LLM intent classifier (Roadmap phase 3)로 자유도 확장
- 이 단계 변화가 G2(인지부담 0)와 충돌하지 않는지 phase 3 진입 전 재평가

---

## 7. Personas

| ID | Persona | Role | 채널 친화도 (Discord) |
|---|---|---|---|
| **A** | **김성훈 팀장** (추정 GM팀장) | 요청자·수신자 (핵심) | 보통 (계정 발급·서버 가입 30분 1회 비용) |
| B | 박지현 마케터 (추정) | 대리 요청자 (셀프서비스 후 역할 소멸 가능) | 보통 |
| C | 이상민 임원 (추정) | 간접 수혜자 (재포워딩) | N/A (요청 안 함) |
| Edge | 정복례 어시스턴트 (추정) | 휴가·외근 시 백업 | **낮음 (3/10)** ← 위험 (O6) |

> 모두 추정 페르소나. phase2 본 구현 전 1회 검증 인터뷰 권장.

---

## 8. User Stories

| US | 시나리오 | 핵심 |
|---|---|---|
| **US-1** | 출근길 모바일 Discord 채널에서 "/주간보고서" 또는 "주간 보고서 보내줘" 발화 → 5분 내 .xlsx 첨부 회신 | 핵심 happy path |
| US-2 | 자연어 변형 ("이번 주 광고 어땠어?", "지난주 결과 줘") 인식 | NLU 자유도 |
| US-3 | 박지현이 같은 채널에서 자기 권한으로 요청 → 다운로드 후 슬랙·이메일로 팀장 핑 | 대리 요청 |
| US-4 | 임원이 매주 동일 형식의 보고서를 팀장에게 받음 (일관성) | 간접 수혜 |
| US-5 | Edge persona "리포트 줘" 단축 발화 → "주간 / 월간 중 어느 거?" 선택지 좁힘 | 엣지 견고성 |
| US-6 | 봇 다운 / API 장애 시 자동 메시지 "다음 영업일 재시도하겠습니다" | 실패 경험 |

---

## 9. Success Metrics / KPIs

(§3 Goals와 1:1 매핑)

- **KPI-1**: 5분 내 수신 ≥ 95%
- **KPI-2**: 재요청 발생 ≤ 5%
- **KPI-3**: 학습 시간 = 0분
- **KPI-4**: 1주 후 NPS ≥ +30
- **KPI-4-1**: 초기 개발 공수 ≤ 3d (Tech 견적 2.5d 대비 buffer 20%)
- **KPI-5**: 수동 개입 ≤ 1회/월
- **KPI-6**: 운영비 ≤ 월 ₩10,000
- **KPI-7**: 채점표 — Discord = 27.5/32.5점 채택 (Slack 30.5 baseline 대비 -3.0이나 사용자 결정 우선)

---

## 10. Risks

| ID | 리스크 | 우선순위 | 가능성/영향 | 완화 |
|---|---|---|---|---|
| R1 | Notion 실시간 봇 한계 | (해소 — Notion 미채택) | H/H | N/A |
| **R2** | 거버넌스·컴플라이언스 (Discord 업무 사용) | **2** | M/M (강등) | O4 해소: 사전 IT 협의 |
| R3-1 | Scope creep (raw→가공이 phase1 분리로 해소) | 3 | 부분 해소 | phase 경계 명문화 |
| R3-2 | Multi-channel 추상화 leaky | 4 | M/M | v1 = Discord 단일, 어댑터 분리만 |
| **R1-A** | NOT 입력 "슬랙 말고"의 비표면적 사유 미파악 | **1** | M/H | O1 해소: 인터뷰 |
| **R1-B** | XLSX 수식 보존 Discord 첨부 무결성 미검증 | **2** | M/H | O2 해소: 0.5d PoC |
| R1-C | NLU 정확도 (v1 키워드 한정 시 G2 약화) | 3 | M/M | C3 monitoring, phase 3 LLM intent |
| R1-D | Notion latency (Notion 미채택으로 영향 무) | (해소) | — | N/A |
| R1-E | 단일 샘플 정당화 한계 | 4 | L/M | O5 해소: phase2 본 구현 시 주간 샘플 재검증 |
| **R6** | 첨부 파일 외부 유출 (Discord 채널 권한 사고) | **2** | L/H | 채널 권한 감사 월 1회 + 90일 자동 삭제 |
| **NEW** | 광고 보고서 내 개인정보 (지원자목록 시트) 미국 서버 업로드 | **2** | M/H | O3 해소: 마스킹 정책 |

---

## 11. Out of Scope / Roadmap

### Out of Scope (v1)

| 항목 | 이유 | 위치 |
|---|---|---|
| 광고 데이터 가공 로직 (raw → FINAL) | **phase1 영역** (TSK-phase1) | W1 |
| 자동 스케줄링 (매주 자동 발송) | C2 RESOLVED = pull-only 확정 | W2 |
| NLU 의도 분류 고도화 (LLM intent classifier) | v2 / phase 3 | C3 |
| 채널 N개 동시 지원 (multi-channel) | v1 = Discord 단일 | R3-2 |
| 모바일 앱 별도 개발 | 기존 Discord 모바일 앱 활용 | W3 |
| Soft push 알림 (자동 발송은 X, 리마인더 메시지만) | pull-only 결정 보호 | Devil R2 D 봉인 |

### Roadmap (post-v1)

| Phase | 내용 | 근거 |
|---|---|---|
| **Phase 3** | **채널 상주 분석 에이전트** ("Reply, don't just deliver") — Discord 채널 안에서 후속 질문 ("CTR 떨어진 이유는?") 대화형 응답 | CEO Moonshot 1 |
| **Phase 4** | **횡적 보고서 확장** — 광고 → 영업 → 인사 → 재무 보고서로 동일 아키텍처 재사용 (Channel Adapter + Data Fetcher 어댑터 모듈) | CEO Moonshot 2 |
| (조건부) | **Slack/Notion 추가 채널** — O1 (NOT 입력 사유) 명확화 시 Hybrid 시나리오 부활 가능 | C4 deferred |

### 후속 액션 (phase2 본 구현 착수 전 권장)

1. **0.5d 스파이크**: Discord 첨부 + XLSX 수식 보존 PoC (R1-B / O2)
2. **사전 IT 협의**: Discord 봇 서버 운영 거버넌스 (O4)
3. **5분 인터뷰**: NOT 입력 "슬랙 말고"의 비표면적 사유 (O1 / R1-A)
4. **개인정보 마스킹 정책**: phase1 Sheet4 지원자목록 처리 (O3)

---

## 12. Decisions Log

### Round 1
- **D-R1** (5/5 conditional → 미통과): R2 의제 강제 인계. 7개 사용자 직접 확인 질문 + 에이전트 작업 항목. [[wiki/decisions/r1-conditional-and-r2-agenda]]

### Round 2 시작 전 (Moderator 인터럽트)
- **D-R2-USER**: 사용자가 4개 핵심 질문 직접 답변
  - Q3: phase1 = "시작 안 함 / 구상만" (단 HANDOFF.md는 계획 완료) → C1 RESOLVED
  - Q4: pull-only 확정 → C2 RESOLVED
  - Q1: "개발 공수 최소" 우선 → 거버넌스 god-node 강등
  - Q5: FINALRESULT-6 151KB 검증 → 첨부 한계 우려 무효화
  - [[wiki/decisions/r2-user-clarifications]]

### Round 2
- **D-R2** (3 agree + 1 conditional → 통과): KPI-7 정량화 완성, Tech 견적 (Slack 30.5 / Discord 27.5 / Notion 20.0), Devil C4 모순 발견. [[wiki/decisions/r2-channel-comparison]]
- Gate 1 PASS / Gate 2 PASS

### Round 3·4 (사용자 결정으로 생략)
- **C4 RESOLVED**: 사용자가 (a) Slack 제외 유지 → **Discord 1순위** 선택
- R3·R4 생략, 최종 PRD 직접 합성으로 진행

---

## 부록 A — 그래프 god-node 매핑 검증

| God-node | 본 PRD 위치 | ✓ |
|---|---|---|
| kpi-channel-scorecard | §4 FR-1 + §3 G4 + §9 KPI-7 | ✓ |
| persona-team-lead | §3 G1 + §7 Persona A | ✓ |
| ux-design-principles | §4 FR-6 + §5 NFR | ✓ |
| notion-api | §4 FR-1 채점표 (Notion 20점) + §11 Roadmap 후속 채널 후보 | ✓ |
| risk-governance-and-compliance | §6 O3·O4 + §10 R2 + 신규 개인정보 리스크 | ✓ |
| r1-conditional-and-r2-agenda | §12 Decisions Log | ✓ |

---

## 부록 B — 세션 메타데이터

- **PRD MAS Mode**: 경량 4-round (사용자가 8-round 다운그레이드)
- **실행 라운드**: R1 (5/5 conditional) + R2 (3 agree + 1 conditional 통과) + Gate 1·2 PASS / R3·R4 사용자 결정으로 생략
- **참여 에이전트**: PM / Tech Lead / User Advocate / Devil's Advocate / CEO (R1만)
- **사용자 인터럽트**: 2회 (R2 진입 전 4 질문 + R3 진입 전 C4·R3-R4 진행 방식 결정)
- **Wiki 페이지**: 16 (concepts 5 / entities 3 / risks 3 / visions 2 / decisions 3)
- **Graph 노드/엣지**: 14 / 30 (god-nodes 6)
- **Contradictions**: 4건 — C1·C2 resolved / C3 monitoring / C4 resolved (사용자 결정)
- **세션 디렉토리**: `.prd-session/`

---

**작성**: PRD MAS 토론 + Moderator 합성 / **검수**: 본 사본을 phase2 본 구현 착수 전 1회 점검 권장 (특히 §6 Open Questions의 8개 후속 액션).
