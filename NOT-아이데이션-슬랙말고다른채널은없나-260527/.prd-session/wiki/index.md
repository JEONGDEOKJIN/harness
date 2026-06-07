# PRD Wiki Index
Last updated: Round 1

**Source idea:** 팀장님이 '어딘가'에서 '주간 보고서 보내줘'라고 하면 다운로드 받게 하고 싶다. 슬랙 말고 노션/디스코드 등 다른 채널을 통한 요청 방법은 없을까?

**Complexity:** 6.5/10 → 원 산정 max_rounds=8 / 사용자 다운그레이드 → **max_rounds=4, gates=[2, 2, 4, 4]** (R2에서 Gate1·2 순차, R4에서 Gate3·4 순차)

**Started:** 2026-05-27

**PARA Context:**
- PRJ: GM-팀장님 광고 보고서 자동화-260527
- TSK (phase2): 슬랙으로 받을 수 있게 하기
- NOT: 슬랙 말고 다른 채널은 없나 (이데이션)
- 후보 채널: Notion, Discord (사용자 명시)
- 보고서 성격: raw data → 가공된 광고 리포트(추정)

## Pages by Category

### concepts/ (5)
- [[wiki/concepts/persona-team-lead]] — Persona A 김성훈 팀장 (요청자·수신자 핵심)
- [[wiki/concepts/personas-secondary]] — 박지현/이상민/정복례 (보조·엣지)
- [[wiki/concepts/kpi-channel-scorecard]] — KPI-7 채점표 (5축, CEO 7축 권고)
- [[wiki/concepts/ux-design-principles]] — 무온보딩/요청=회신/ACK/파일포맷
- [[wiki/concepts/moscow-priorities]] — M/S/C/W 우선순위

### entities/ (3)
- [[wiki/entities/notion-api]] — Notion API (트리거 후보 #1, webhook 한계)
- [[wiki/entities/discord-api]] — Discord API (트리거 후보 #2, 거버넌스 우려)
- [[wiki/entities/data-source-and-storage]] — Meta Ads / Cloudflare R2 / Python on Cloud Run

### risks/ (3)
- [[wiki/risks/risk-notion-realtime-gap]] — R1 우선순위 1 H/H 완화 모호
- [[wiki/risks/risk-governance-and-compliance]] — R2 컴플라이언스 + 거버넌스 차단
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]] — R3 scope creep + 모델 충돌

### visions/ (2)
- [[wiki/visions/vision-natural-language-data-interface]] — V1 자연어 + 머무는 곳 (CEO 북극성)
- [[wiki/visions/vision-moonshots]] — Moonshot 1 (채널 상주 에이전트) + 2 (횡적 보고서 확장)

### decisions/ (1)
- [[wiki/decisions/r1-conditional-and-r2-agenda]] — R1 conditional 합의 + R2 의제 인계

## Open Disputes
- OQ-1: pull vs push 모델 (Devil Killer Question) — R2 사용자 인터뷰 필요
- OQ-2: v1 단일 채널 (Notion/Discord/Slack 중 1개) — R2 핵심 결정
- OQ-3: 거버넌스 차단 여부 (Slack 빠뜨린 이유) — R2 사용자 직접 확인
- OQ-4: 페르소나 검증 (모두 추정) — R2 User 후속

## Contradictions
3 unresolved — see contradictions.md
- C1: phase2 이름 ↔ NOT 주제
- C2: 정기성 vs on-demand 모델
- C3 (monitoring): 자연어 자유도 vs 정확도

## Orphans
(none yet — 모든 페이지가 양방향 링크 보유)
