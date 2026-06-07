---
title: V1 — 조직의 자연어 데이터 인터페이스 (CEO 북극성)
category: vision
created_round: 1
last_updated_round: 1
status: active
---

# V1 — 자연어 + 그들이 이미 머무는 곳

## Summary

CEO Round 1의 북극성 비전. 본 PRD는 단순히 "팀장에게 파일 보내기"가 아니라 **"조직의 자연어 데이터 인터페이스"의 두 번째 단계**. 1년 뒤 모든 임원은 자기가 머무는 도구(노션·디스코드·카카오워크 등) 안에서 자연어 한 마디로 데이터를 받는 세상. 채널은 사람마다 다르지만, **인터페이스는 동일 — 자연어 + 그들이 이미 머무는 곳**.

## Details

### 4개 트렌드 동시 수렴 (왜 지금인가)

1. **기술 트렌드 — LLM tool-use 성숙**: 2025년부터 OpenAI/Anthropic의 tool-use API가 production-ready. 자연어 → 구조화된 API 호출 변환 비용이 1년 전 대비 1/10.
2. **행동 변화 — Slack 피로**: 사내 협업 도구 파편화 임계점. "데이터 받으러 Slack 따로 켜야 한다"는 마찰. **내가 있는 곳에 데이터가 오는 것**이 새 표준.
3. **시장 트렌드 — Notion AI / Discord 봇 생태계 성숙**: Notion API v2 코멘트 webhook, Discord 슬래시 명령 + interactions API가 2024-2025년 안정화. **"3년 빠르면 망하고 3년 늦으면 카피"의 한가운데가 지금**.
4. **규제·내부 정책 — 채널별 OAuth 권한 자연스러운 위임**: GA4/Meta Ads 데이터 사내 유통 권한 관리가 엄격해지는 추세. 채널별 OAuth 분리가 오히려 **"이 채널에서 받을 수 있는 사람 = 이 데이터를 볼 수 있는 사람"** 자연 권한 위임. Slack DM 단일보다 보안 설계 청결.

### 인터페이스 동일성 원칙

- 노션 페이지 코멘트 / 디스코드 슬래시 명령 / 카카오워크 메시지 — 채널은 달라도
- **자연어 입력 + 같은 채널 회신** 원칙은 동일
- [[wiki/concepts/ux-design-principles]] "요청 채널 == 회신 채널"이 이 비전의 1차 구현

### Vision과 Devil의 긴장

- Devil: vision-driven scope inflation 경고 (CEO가 "야심차게 multi-channel 다 지원"으로 가면 위험)
- CEO 응답: **"이번 결정이 후속 결정과 일관되도록"** 방향만 잡는 역할, PRD deliverable은 PM의 "채널 선정 결정 + 11개 섹션" 그대로

### Vision이 PM/Tech에 미치는 영향 (CEO 권고)

- [[wiki/concepts/kpi-channel-scorecard]]에 **sub-axis 6 "phase 3 에이전트 상주 적합성"** 추가
- [[wiki/concepts/kpi-channel-scorecard]]에 **sub-axis 7 "데이터 페치 모듈화"** NFR 1줄 명시

## Sources

- rounds/round-1-ceo.md (Vision, Opportunity 섹션)
- rounds/round-1-devil.md (scope inflation 경고)
- rounds/round-1-user.md ("팀장 머릿속에 봇이 보이지 않게 녹아드는 것" 보강)

## Related

- [[wiki/visions/vision-moonshots]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/concepts/ux-design-principles]]
- [[wiki/concepts/persona-team-lead]]

## History

- Round 1: CEO 북극성 선언; User 비전 보강; Devil 인플레이션 경고
