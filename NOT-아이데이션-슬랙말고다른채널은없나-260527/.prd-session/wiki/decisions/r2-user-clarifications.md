---
title: D-R2-USER — Round 2 시작 전 사용자 직접 답변 (Moderator 인터럽트)
category: decision
created_round: 2
last_updated_round: 2
status: active
---

# D-R2-USER — Round 2 시작 전 사용자 직접 답변

## Summary

R1 conditional 합의 후 R2 진입 전, **에이전트 토론으로 해결 불가능한 4개 핵심 질문에 대한 사용자 직접 답변**. Devil's Advocate가 R1에서 권고한 "인터뷰 1회"의 실현. 이 답변 4개로 **god-node Risk 2개와 contradictions 2건이 즉시 해소**되어 R2 의제가 극적으로 단순화됨.

## Details

### Q3 — phase1 상태
- **답변**: "시작 안 함 / 구상만 되었음"
- **검증 (Moderator)**: phase1 폴더 HANDOFF.md 검토 결과 **계획·매핑·RULE 4개·실행 시퀀스 확정 + raw 수신 대기 상태**. 사용자 답변은 "Slack 봇 부분"에 한정된 의미. **phase1 = Python 가공 스크립트(별개), phase2 = 채팅 채널 인터페이스(본 PRD)**로 명확히 분리됨.
- **결과**: [[wiki/contradictions]] C1 RESOLVED. CEO "Slack failover 2순위" 안 폐기. 본 NOT은 **단일 1순위 채널 선정**으로 진행.

### Q4 — pull vs push (Devil Killer Question)
- **답변**: "On-demand pull (팀장이 원할 때 자연어로 요청)"
- **결과**: [[wiki/contradictions]] C2 RESOLVED. pull-only 모델 확정. PM W2 / CEO Vision / User Story 모두 정합. push는 reject. Devil의 인터뷰 권고 실현됨.

### Q1 — 거버넌스
- **답변**: "우선, 개발 공수가 가장 적게 드는 걸 추천해줘"
- **해석**:
  - 거버넌스는 **차단 변수가 아님** (Slack/Notion/Discord 모두 설치 가능 가정)
  - **의사결정 1순위 기준 = 개발 공수**
  - [[wiki/risks/risk-governance-and-compliance]] 심각도 1단계 강등 (H/M → L/M)
- **결과**: KPI-7 sub-axis 4 "운영 비용" → **"개발+운영 공수 (1d 단위)"** 재정의 (R2 PM 의제)

### Q5 — 보고서 사양
- **답변**: phase1 폴더의 FINALRESULT-6-최종_디벨로켓_월간보고서_20260514.xlsx 참조
- **검증 (Moderator)**:
  - 파일 크기: **151 KB** (≪ Notion 5MB, Slack 1GB, Discord 25MB 모두 여유)
  - 4 시트: Executive / 모집현황 / 예산집행 / 지원자목록
  - **수식 400개 보존 필수** (RULE-1)
  - 데이터 소스 5종: Google / Looker / Meta / Admin / Naver
- **결과**:
  - [[wiki/risks/risk-scope-creep-and-pull-vs-push]] 첨부 한계 우회 시나리오 사실상 무효화
  - NFR 단순화: presigned URL 분기 로직 불필요, 모든 채널 직접 첨부 가능
  - 가공 엔진 = phase1 Python 스크립트 (별개)

## R2 진입 시 의제 재구성

R1에서 정의한 R2 의제 7개 질문 중 4개가 위에서 해소. 남은 의제:

1. **PM**: KPI-7 채점표 정량화 (sub-axis 4 재정의 "개발+운영 공수 1d 단위" + sub-axis 6·7 추가 + 각 축 1~5점 척도 정의)
2. **Tech**: 3 채널 개발 공수 1d 단위 견적 (Slack/Notion/Discord). 샘플 파일 사양 기반 — 수식 보존 + 첨부 + 트리거 인식.
3. **User**: 자연어 변형 표현 5~10개 샘플 + Edge persona 시나리오 재검토 (phase1 컨텍스트 반영)
4. **Devil**: 클로저. "개발 공수 추천이라는 사용자 답변이 단순함에 매몰될 위험" 등 신규 비판 + R1 OQ 잔존 점검
5. **Gate 1 + Gate 2** 순차 실행 (gate_schedule [2,2,4,4])

## Sources

- Moderator AskUserQuestion 응답 (2026-05-27)
- phase1 폴더 HANDOFF.md (168행 검증)
- phase1 FINALRESULT-6 파일 메타 (151KB, 4시트)

## Related

- [[wiki/contradictions]] (C1, C2 resolved)
- [[wiki/decisions/r1-conditional-and-r2-agenda]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/risks/risk-governance-and-compliance]] (강등)
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]] (첨부 우회 무효화)
- [[wiki/entities/data-source-and-storage]] (phase1 분리 확인)

## History

- Round 2 시작 전: Moderator가 사용자에게 4개 핵심 질문 직접 확인 → C1·C2 resolved + 의제 단순화
