---
title: D-R2 — Round 2 채널 비교 결과 (개발 공수 + KPI-7)
category: decision
created_round: 2
last_updated_round: 2
status: pending_user_decision
---

# D-R2 — Round 2 채널 비교 결과

## Summary

Round 2 합의 통과 (3 agree + 1 conditional, 4명 라운드 정족수 충족). Tech 정량 견적 + User UX 비교 + PM KPI-7 채점표(7축, sub-axis 4 가중치 ×1.5) 결과 **Slack이 1순위**로 도출. 그러나 본 NOT 원 입력("슬랙 말고")과 충돌하는 [[wiki/contradictions]] C4 발생 → R3 진입 전 사용자 결정 필요.

## Details

### 개발 공수 견적 (Tech R2)

| 작업 | Slack | Notion | Discord |
|---|---|---|---|
| (1) 트리거 인식 | 0.5d (Slash command) | 1.5d (DB polling) | 0.5d (Slash command) |
| (2) 인증 + 사용자 매핑 | 0.5d | 1.0d (integration + share) | 0.5d |
| (3) 파일 첨부 출력 | 0.5d | 1.0d (file block API 검증 필요) | 0.5d |
| (4) 봇 호스팅 + 배포 | 0.5d | 0.5d | 0.5d |
| (5) 자연어/슬래시 명령 파싱 | 0.5d | 0.5d | 0.5d |
| **합계** | **2.5d** | **4.5d** | **2.5d (위험)** |

(Discord 위험 = 회사 보안 정책 차단 가능성 + 게이밍 인식)

### KPI-7 채점 (PM R2 정량화)

| sub-axis | 가중치 | Slack | Notion | Discord |
|---|---|---|---|---|
| 1. 트리거 자연도 | ×1 | 5 | 2 (polling) | 5 |
| 2. 인증 신뢰도 | ×1 | 5 | 4 | 3 |
| 3. 파일 전달 품질 | ×1 | 5 | 3 | 4 |
| **4. 개발+운영 공수** | **×1.5** | **5 (2.5d)** | **2 (4.5d)** | **5 (2.5d)** |
| 5. 확장성 | ×1 | 4 | 3 | 3 |
| 6. phase 3 에이전트 상주 적합성 | ×1 | 4 (Bolt SDK 대화) | 3 | 5 (WebSocket) |
| 7. 데이터 페치 모듈화 | ×1 | 5 (어댑터 분리) | 4 | 5 |
| **합계 (32.5 만점)** |  | **30.5** | **20.0** | **27.5** |
| **Slack 대비 차이** |  | — | -10.5 | -3.0 |

**해석**: Slack 기준 +3점 이상인 채널 없음 → **PM KPI-7 자기 부정 규칙에 따라 Slack 채택이 valid outcome**.

### Edge Persona 친화도 (User R2)

| 측면 | Slack | Notion | Discord |
|---|---|---|---|
| 학습 곡선 | 가장 낮음 (이미 익숙) | 보통 (코멘트 UI 학습) | 가장 높음 (서버 가입·앱 설치) |
| 모바일 UX | 우수 | 보통 (코멘트 어색) | 우수 |
| Edge persona (정복례 등) 친화 | 8/10 | 6/10 | 3/10 |
| 일회성 마찰 | 0 (기존 사용) | 낮음 | 높음 (계정·서버) |

### Devil 신규 H/H Risks (R2)

| ID | 리스크 | 영향 |
|---|---|---|
| R1-A | 단순함에 매몰되어 Slack 회귀 (NOT 주제 부정) | C4 모순으로 격상 |
| R1-B | 수식 보존 채널 첨부 무결성 검증 부재 | PoC 0.5d 필수 |
| R1-C | NLU 정확도 낙관 (v1 키워드 한정 시 G2 약화) | C3 monitoring 잔존 |
| R1-D | Notion polling latency vs NFR p95 < 120s | R1 risk 유지 |
| R1-E | 단일 샘플 FINALRESULT-6으로 모든 결정 정당화 | R3에서 추가 샘플 권고 |

### Devil 신규 Killer Question

> **"Tech 견적에서 Slack이 1순위가 된 지금, PM의 의사결정 트리는 (a) Slack 제외 유지 / (b) Slack 재허용 / (c) Slack PoC + 차순위 채널 점진 추가 — 셋 중 무엇인가?"**

이 질문이 R3·R4의 핵심 의제. 사용자 결정 없이 진행 불가.

### Round 2 투표 결과

- PM: **agree** — KPI-7 정량화 완성
- Tech: **agree** — Slack 1순위, R8(Notion file block) PoC 권고
- User: **agree** — 양자택일은 Notion, 3자 비교는 Slack
- Devil: **conditional** — C4 모순 사용자 확인 필요, 5 OQ 등록 조건

**3 agree + 1 conditional = 합의 통과** (4명 라운드 정족수 충족)

## R3 진입 전 사용자 결정 사항

1. **C4 분기 선택** (필수, 비차단):
   - (a) Slack 제외 유지
   - (b) Slack 재허용 (NOT 주제 재해석)
   - (c) 하이브리드
2. (선택) 추가 샘플 파일 확인 의향
3. (선택) Discord 업무 사용 여부

## Sources

- rounds/round-2-pm.md (KPI-7 정량화)
- rounds/round-2-tech.md (견적 + R8 신규)
- rounds/round-2-user.md (Edge 친화도 + 자연어 샘플)
- rounds/round-2-devil.md (5 OQ + Killer Question + C4 플래깅)

## Related

- [[wiki/contradictions]] (C4 unresolved)
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/decisions/r1-conditional-and-r2-agenda]]
- [[wiki/decisions/r2-user-clarifications]]
- [[wiki/entities/notion-api]]
- [[wiki/entities/discord-api]]

## History

- Round 2: 3 agree + 1 conditional 합의. C4 미해소로 R3 진입 전 사용자 결정 필요.
