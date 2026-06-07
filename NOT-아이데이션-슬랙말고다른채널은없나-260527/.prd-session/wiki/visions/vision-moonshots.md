---
title: V2 — Moonshots (채널 상주 에이전트 + 횡적 보고서 확장)
category: vision
created_round: 1
last_updated_round: 1
status: active
---

# V2 — Moonshots

## Summary

CEO가 제시한 2개 Moonshot. 본 PRD의 직접 deliverable은 아니지만 **이번 채널 선정 결정이 미래 Moonshot을 막지 않도록** sub-axis 6·7로 KPI 채점표에 흔적. PRD §11 Roadmap / Out of Scope에 한 단락씩.

## Details

### Moonshot 1 — 채널 상주 분석 에이전트 ("Reply, don't just deliver")

- **현재 PRD 범위**: 팀장 요청 → 파일 다운로드 = 단방향 pull
- **Moonshot**: 같은 채널 안에서 후속 질문 가능한 대화형 에이전트
  - "CTR이 떨어진 이유는?"
  - "어제 대비 ROAS 비교는?"
  - 봇이 같은 스레드/페이지에서 응답
- **시장 차별화**: "Slack에 파일 던지는 봇"은 100개 있지만 **"노션 페이지 안에 살면서 데이터 질문에 답하는 임원 전용 에이전트"**는 거의 없음 → 이게 phase 3-4의 진짜 해자(moat)
- **PRD 영향**: [[wiki/concepts/kpi-channel-scorecard]] **sub-axis 6 "phase 3 에이전트 상주 적합성"** 추가 — 양방향 대화 가능 채널인지 채점에 반영
- **현재 위치**: `Open Questions / Roadmap` (phase 3 예고 한 단락)

### Moonshot 2 — 횡적 보고서 확장 ("광고 → 영업 → 인사 → 재무")

- **확장 경로**: 동일 아키텍처(자연어 트리거 → 데이터 가공 → 채널 회신)가 영업 파이프라인 / 채용 펀넬 / 재무 일일 요약으로 **재료만 갈아끼우면 횡 복제 가능**
- **차별화**: "팀장 1인 편의 도구"에서 출발 → "채널 무관 자연어 데이터 인터페이스"라는 **카테고리 정의 SaaS**로 확장
- **PRD 영향**: 광고 데이터 스키마에만 종속되지 않도록 **트리거 파싱 레이어 ↔ 데이터 페치 레이어 분리**를 phase 2 아키텍처 원칙으로 못박기 → sub-axis 7 "데이터 페치 모듈화" NFR
- **현재 위치**: `Out of Scope` (흔적은 NFR 1줄)

## CEO 5분 즉시 액션 (꿈만 꾸는 CEO 방지)

1. **팀장 본인 1줄 질문**: "평일 9-18시 중 가장 오래 켜두는 협업 도구 하나만 꼽으면 뭐예요?" — O1 해소 30초 액션
2. **phase 1 Slack 결과물 현재 상태 1줄 확인**: 동작/미완/폐기 검토 중 — O3 해소
3. **샘플 리포트 1개 파일 크기·형식 측정**: O4 해소 — XLSX MB 단위·시트 수. Notion 첨부 한계(5MB) 초과 여부 즉시 판정

## Sources

- rounds/round-1-ceo.md (Moonshot 1·2 + 5분 액션)
- rounds/round-1-pm.md (sub-axis 추가 권고 수용)
- rounds/round-1-tech.md (아키텍처 모듈화 동의)

## Related

- [[wiki/visions/vision-natural-language-data-interface]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/entities/data-source-and-storage]]

## History

- Round 1: CEO Moonshot 1·2 제시; PM·Tech 부분 수용
