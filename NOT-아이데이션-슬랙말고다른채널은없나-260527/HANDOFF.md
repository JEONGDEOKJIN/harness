# HANDOFF — 슬랙 말고 다른 채널은 없나 (이데이션)

> 처음 본 사람을 위한 1장 인계서. **본 NOT의 결론, 어디까지 왔는지, 그리고 phase2 본 구현 착수자가 무엇부터 해야 하는지** 파악 가능.

| 항목 | 값 |
|---|---|
| 작업 디렉토리 | `…/PRJ-GM-팀장님 광고 보고서 자동화-260527/TSK-phase2-슬랙으로받을수있게하기/NOT-아이데이션-슬랙말고다른채널은없나-260527/` |
| 세션 종류 | PRD MAS (Multi-Agent System) — 4-round 다운그레이드 + 2회 사용자 인터럽트 |
| 시작일 | 2026-05-27 |
| 완료일 | 2026-05-28 |
| 진행 단계 | **완료 — PRD 산출 + 4개 후속 액션 권고** |
| 다음 트리거 | phase2 본 구현 착수 (TSK-phase2 본 작업) |

---

## 0. 한 줄 요약

**Slack 외 채널 이데이션 결과 → Discord 1순위 채택**. 단, **정량 분석(KPI-7 채점·Tech 견적·User UX)에서는 Slack이 우위**(30.5/32.5점)였으나 사용자가 원 NOT 입력("슬랙 말고")을 고수하여 Discord(27.5점)로 결정. 이 불일치는 PRD §10 Risk R1-A로 솔직히 기록되었으며, **phase2 본 구현 착수 전 5분 인터뷰로 "비표면적 사유" 명확화 권장**.

---

## 1. 입출력 구조

### 1.1 입력
- **원 아이디어** (`.prd-session/input.md`): "팀장님이 '어딘가'에서 '주간 보고서 보내줘'라고 하면 다운로드 받게 하고 싶다. 슬랙 말고 노션이나 다른 소통 방식은 없을까?"
- **사용자 명시 후보 채널**: Notion, Discord
- **보고서 성격**: phase1의 `FINALRESULT-6-최종_디벨로켓_월간보고서_20260514.xlsx` (151 KB, 4시트, 수식 400개 보존 필수)

### 1.2 출력
| 산출물 | 경로 |
|---|---|
| **최종 PRD** | `2026-05-27-슬랙말고-채널-PRD.md` (17.6 KB, 11 표준 섹션) |
| 세션 사본 | `.prd-session/final-prd.md` (동일) |
| 위키 트리 (16 페이지) | `.prd-session/wiki/` (concepts 5 / entities 3 / risks 3 / visions 2 / decisions 3 + index + contradictions) |
| Graph 시각화 | `.prd-session/graph/graph.html` ← **브라우저 직접 열기** (force-directed, 클릭 시 노드 메타 표시) |
| Graph 보고서 | `.prd-session/graph/GRAPH_REPORT.md` (god-node 분석) |
| Graph 데이터 | `.prd-session/graph/graph.json` (14 노드, 30 엣지, 6 god-nodes) |
| Raw 라운드 출력 | `.prd-session/rounds/round-{1,2}-{pm,tech,user,devil,ceo}.md` (9 파일, **read-only**) |
| Gate 보고 | `.prd-session/qa-gates/gate-{1,2}.md` (둘 다 PASS) |
| 세션 상태 | `.prd-session/state.json` |

---

## 2. §RULE — 사용자 확정 결정사항

본 세션에서 사용자가 직접 답한 결정 항목 (변경 시 PRD 재합성 필요).

### RULE-1 — 채널 선정: Discord 1순위 (정량 결과 무시)
> 사용자 확정 (2026-05-27): C4 분기 (a) Slack 제외 유지 → Discord 1순위

- 정량 분석 우승자는 **Slack (30.5점, 2.5d 견적)** 이었으나, 사용자가 NOT 입력("슬랙 말고") 고수.
- **Discord (27.5점, 2.5d 견적)** 가 v1 채널.
- Notion (20.0점, 4.5d)은 비채택. phase 3+ Roadmap 후보로 보관.
- Slack baseline 점수는 phase1 미시작 가정 하 이론치 → 실제 PoC 시 변동 가능.

### RULE-2 — Pull-only 모델 (Devil Killer Question 답)
> 사용자 확정 (2026-05-27): Q4 — "On-demand pull (팀장이 원할 때 자연어로 요청)"

- 자동 스케줄링 (매주 월요일 9시 발송 등) **금지**. PRD §11 W2.
- Soft push (자동 발송 X, 리마인더 메시지만)도 v1 제외 (Devil R2 D 봉인).
- 자연어 또는 슬래시 명령으로 트리거만.

### RULE-3 — 의사결정 1순위 = 개발 공수
> 사용자 확정 (2026-05-27): Q1 — "우선, 개발 공수가 가장 적게 드는 걸 추천해줘"

- KPI-7 sub-axis 4 "운영 비용" → **"개발+운영 공수 (1d 단위)"** 재정의 + 가중치 ×1.5.
- 거버넌스는 차단 변수 아님 (`wiki/risks/risk-governance-and-compliance` H/M → L/M 강등).
- Discord 채택 후 개발 공수 KPI-4-1 = **≤ 3d** (Tech 견적 2.5d + buffer 20%).

### RULE-4 — phase1 ↔ phase2 분리 명확
> Moderator 검증 (2026-05-27): phase1 HANDOFF.md 확인 결과 분리 명확

- **phase1** = Python 가공 스크립트 (raw 5종 → FINAL XLSX). HANDOFF.md에 계획 완료, raw 수신 대기 상태.
- **phase2 (본 NOT)** = 채팅 채널 인터페이스. phase1 산출물(FINAL XLSX)을 트리거·전달.
- 본 NOT은 phase1 가공 로직을 **건드리지 않음** (§11 Out of Scope W1).
- phase2 봇은 phase1 Python 스크립트를 subprocess 또는 Job Queue로 호출.

### RULE-5 — 단일 채널 v1 (Multi-channel 봉인)
> Devil 도전 + 사용자 결정 정합 (2026-05-27)

- v1 = **Discord 단일**. Channel Adapter는 plug-in 인터페이스로 추상화하되 multi-channel 동시 지원 reject.
- Slack/Notion 추가는 Roadmap (post-v1).

---

## 3. PRD MAS 진행 단계 (실행 순서)

| # | 단계 | 산출물 | 상태 |
|---|---|---|---|
| 0 | Scope Estimator (Round 0) — 복잡도 6.5/10, max_rounds=8 산정 후 사용자 다운그레이드 = 4 | state.json | ✅ 완료 |
| 1 | Round 1 — 5명 전원 발언 (CEO 포함) | round-1-{pm,tech,user,devil,ceo}.md | ✅ 완료 (5/5 conditional) |
| 1.5 | Wiki Ingest R1 (14 페이지) + Graph Update (14 노드/30 엣지/6 god-nodes) | wiki/, graph/ | ✅ 완료 |
| 2 | **Moderator 인터럽트 #1** — 사용자에게 4개 핵심 질문 직접 확인 | wiki/decisions/r2-user-clarifications.md | ✅ 완료 |
| 3 | Round 2 — 4명 라운드 (PM/Tech/User/Devil, CEO 부재) | round-2-{pm,tech,user,devil}.md | ✅ 완료 (3 agree + 1 conditional, 통과) |
| 3.5 | Wiki/Graph 갱신 + Gate 1·2 검증 | wiki/decisions/r2-channel-comparison.md, gate-1.md, gate-2.md | ✅ 완료 (둘 다 PASS) |
| 4 | **Moderator 인터럽트 #2** — C4 분기 + R3·R4 진행 방식 결정 | (대화) | ✅ 완료 |
| 5 | Round 3·4 생략 (사용자 결정) | — | ⏭ Skipped |
| 6 | 최종 PRD 합성 | 2026-05-27-슬랙말고-채널-PRD.md | ✅ 완료 |
| 7 | 핸드오프 작성 (본 문서) | HANDOFF.md | ✅ 완료 (2026-05-28) |

---

## 4. 핵심 발견 (Insight)

### 4.1 god-nodes (반드시 PRD에 등장해야 하는 6개)

| God-node | Degree | Type | PRD 위치 |
|---|---|---|---|
| **kpi-channel-scorecard** | 8 | Concept | §4 FR-1, §3 G4, §9 KPI-7 |
| persona-team-lead | 5 | Concept | §3 G1, §7 Persona A |
| ux-design-principles | 5 | Concept | §4 FR-6, §5 NFR |
| notion-api | 5 | Entity | §4 채점표, §11 Roadmap |
| risk-governance-and-compliance | 5 | Risk | §6 O3·O4, §10 R2 |
| r1-conditional-and-r2-agenda | 5 | Decision | §12 Decisions Log |

**KPI-7 채점표가 절대 god** (degree 8) → PRD의 의사결정 도구. 다른 보고서 채널 결정도 이걸로 가능.

### 4.2 모순 추적 (Contradictions)

| ID | 모순 | 상태 |
|---|---|---|
| C1 | phase2 이름("슬랙으로 받기") ↔ NOT 주제("슬랙 말고") | ✅ resolved — phase 이름은 명목적, 단일 1순위 채널 선정 |
| C2 | "주간"(정기) ↔ "보내줘"(on-demand) | ✅ resolved — pull-only 확정 (RULE-2) |
| C3 | 자연어 자유도 ↔ NLU 정확도 | 🟡 monitoring — v1=키워드, v2=LLM intent |
| **C4** | "개발 공수 최소" (Slack 우위) ↔ "슬랙 말고" 원 입력 | ✅ resolved — 사용자가 NOT 입력 고수, Discord 채택 (RULE-1) |

### 4.3 정량 분석 결과 (참조 가치 — 향후 채널 추가 시 활용)

| Sub-axis | 가중치 | Slack | Discord | Notion |
|---|---|---|---|---|
| 1. 트리거 자연도 | ×1 | 5 | 5 | 2 |
| 2. 인증 신뢰도 | ×1 | 5 | 3 | 4 |
| 3. 파일 전달 품질 | ×1 | 5 | 4 | 3 |
| **4. 개발+운영 공수** | **×1.5** | **5 (2.5d)** | **5 (2.5d)** | **2 (4.5d)** |
| 5. 확장성 | ×1 | 4 | 3 | 3 |
| 6. phase 3 에이전트 상주 | ×1 | 4 | 5 | 3 |
| 7. 데이터 페치 모듈화 | ×1 | 5 | 5 | 4 |
| **합계 (32.5 만점)** |  | **30.5** | **27.5** | **20.0** |

---

## 5. 미결 사항 / phase2 본 구현 착수 전 권장 후속 액션

> 본 PRD는 미해결 항목을 숨기지 않고 솔직히 기록함. §6 Open Questions에 8건.

| # | 항목 | 권장 액션 | 소요 |
|---|---|---|---|
| **1** | **O2 / R1-B**: Discord 첨부 XLSX 수식 400개 보존 무결성 검증 안 됨 | **0.5d PoC** — FINALRESULT-6을 Discord 채널에 봇으로 첨부 후 다운로드, 수식 깨짐 확인 | 0.5d |
| **2** | **O1 / R1-A**: 사용자가 "슬랙 말고"라고 한 비표면적 사유 명확화 안 됨 | **5분 인터뷰** — 사용자에게 "회사 Slack 사용 가능한가? 팀 문화는?" 등 1줄 질문 | 5분 |
| **3** | **O4**: Discord 회사 보안 정책 / 봇 서버 운영 거버넌스 | **사전 IT 협의** — Discord 봇 + 자체 호스팅 (Cloud Run) 허용 여부 | 30분~1h |
| **4** | **O3**: phase1 Sheet4 "지원자목록" 개인정보 필드의 Discord 미국 서버 업로드 | **마스킹 정책 결정** — 이메일·연락처 필드 마스킹 vs 시트 제외 vs 동의 절차 | 0.5d |
| 5 | O5 / R1-E: 단일 샘플 (FINALRESULT-6 월간) 정당화 한계 | 주간 보고서 샘플 1회 생성 후 어댑터 정합성 재검증 | phase2 진행 중 |
| 6 | O6: Edge persona (정복례 등) 시나리오 — Discord 친화도 3/10 위험 | v1에서 최소 지원 (자동 권한 요청 메시지만), 본격 대응은 phase 3 | phase2 진행 중 |
| 7 | O7: Slack baseline 30.5점은 이론치 — 실제 PoC 시 견적 변동 가능 | (조건부) 사용자가 향후 Slack 재고려 시 PoC 0.5d | 보류 |
| 8 | O8 (C3 monitoring): v2 NLU 자유도 확장이 G2(인지부담 0)와 충돌 안 하는지 | phase 3 진입 전 재평가 | post-v1 |

**가장 시급한 4개**: 위 #1~#4. 이 4개를 해소하지 않고 phase2 본 구현 들어가면 **수식 깨짐 / IT 차단 / 개인정보 사고 / 채널 선택 재논의** 위험.

---

## 6. phase2 본 구현 시작 시 무엇부터?

phase2 본 구현(TSK-phase2-슬랙으로받을수있게하기) 착수 시점에 다음 순서 권장:

1. **§5 후속 액션 #1·#2·#3·#4 먼저** (총 ~1d 이내)
2. **#1 PoC 결과**가 부정적(수식 깨짐)이면 → 출력 포맷 변경 (.pdf 변환 또는 다른 채널 재검토)
3. **#2 인터뷰 결과**가 "Slack 사용 가능"이면 → C4 재오픈, RULE-1 재평가 (Slack 1순위 전환 검토)
4. **#3 IT 협의 결과**가 부정적이면 → Notion 4.5d 또는 다른 채널 재논의
5. **#4 개인정보 결정** 후 phase1 → phase2 인계 인터페이스 정의
6. Discord 봇 PoC 시작:
   - bot token 발급 + 서버 생성 + 봇 초대
   - Slash command `/주간보고서` 등록
   - phase1 Python 스크립트 호출 → FINALRESULT XLSX 반환
   - 첨부 + ack 응답
   - 자연어 키워드 화이트리스트 10개 (`{주간, 이번 주, 지난주, 월간, 이번 달, 보고서, 리포트, 결과, 광고, 성과}`)
7. KPI-1 (5분 내 응답 95%) 측정 시작
8. (병렬) phase1 raw 데이터 수신 → Python 스크립트 실행 → FINAL XLSX 생성 가능 확인

---

## 7. 환경 / 도구 메모

- **WSL Ubuntu 24.04** (현 세션 환경)
- **PRD MAS 플러그인**: `/home/nextinnovation/.claude/plugins/marketplaces/local-prd-mas/`
- 세션 디렉토리: `.prd-session/` (PARA 룰에 따라 NOT 폴더 안에 위치)
- **Discord 봇 개발 권장 스택** (Tech R2 견적 기준):
  - discord.py (Python) 또는 discord.js (Node)
  - 호스팅: Cloud Run (~10 USD/월) 또는 Fly.io
  - bot token: Discord Developer Portal → Application
  - Slash command: `discord.app_commands` (discord.py 2.0+)
- **phase1 Python 환경**: pandas / openpyxl 미설치 (phase1 HANDOFF.md §6 참조)

---

## 8. 관련 파일

### 본 NOT 폴더
- `2026-05-27-슬랙말고-채널-PRD.md` ← **최종 PRD 본문**
- `.prd-session/` ← PRD MAS 세션 디렉토리 (위키·그래프·라운드·게이트 모두)
- `HANDOFF.md` ← 본 문서

### 상위 TSK 폴더 (phase2 본 구현 시 작업 위치)
- `…/TSK-phase2-슬랙으로받을수있게하기/` — Discord 봇 구현이 이 폴더로 진입

### 자매 TSK 폴더 (phase1 — 가공 엔진)
- `…/TSK-phase1-주간보고서-팀장님버전-파이썬코드로 만들기-260524/HANDOFF.md`
- `FINALRESULT-6-최종_디벨로켓_월간보고서_20260514.xlsx` ← 본 PRD의 출력 reference 파일
- `RAWDATA-1~5` ← phase1 입력 (광고 raw 5종)

### 외부 참조
- PRD MAS 설계 문서: `2026-05-24-prd-mas-design-v2.md` (있다면)
- Karpathy llm-wiki: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- graphify: https://github.com/safishamsi/graphify

---

## 9. 의사결정 트레이스 (감사용)

향후 "왜 Discord를 골랐지?"를 거꾸로 추적할 수 있도록.

```
R0 산정 → max_rounds=8 (복잡도 6.5) → 사용자가 경량 모드 4로 다운그레이드
  ↓
R1 (5명 conditional) → 7개 사용자 직접 확인 질문 → R2 의제로 인계
  ↓
R2 진입 전 인터럽트: 4개 질문 답변
  - phase1 미시작 (단 HANDOFF.md는 계획 완료) → C1 RESOLVED
  - pull-only 확정 → C2 RESOLVED
  - "개발 공수 최소" → KPI-7 가중치 재조정
  - 샘플 파일 151KB 검증 → 첨부 한계 risk 무효화
  ↓
R2 (4명, 3 agree + 1 conditional 통과)
  - Tech: Slack 1순위 (30.5점, 2.5d)
  - User: 양자택일=Notion, 3자=Slack
  - PM: KPI-7 정량화 완성
  - Devil: C4 모순 발견 ("개발 공수 최소" ↔ "슬랙 말고")
  ↓
Gate 1·2 PASS
  ↓
R3 진입 전 인터럽트: C4 + R3/R4 진행 방식
  - C4 분기 (a) "Slack 제외 유지 → Discord 1순위" 선택
  - R3·R4 생략, 곧바로 PRD 합성 선택
  ↓
최종 PRD 합성 → 2026-05-27-슬랙말고-채널-PRD.md
  ↓
핸드오프 작성 (2026-05-28) → 본 문서
```

---

**완료**: 본 NOT-아이데이션 노트는 종결. **다음 트리거**: TSK-phase2 본 구현 착수 (§6의 4개 후속 액션 우선).
