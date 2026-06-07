---
title: Notion API (트리거 후보 채널 #1)
category: entity
created_round: 1
last_updated_round: 1
status: active
---

# Notion API

## Summary

Notion 공식 API. 본 PRD에서 **자연어 트리거 인식과 파일 회신**의 후보 채널 #1. 코멘트/페이지/DB 변경 감지가 핵심 메커니즘이지만 **공식 webhook이 enterprise 한정(추정·검증 필요)** → 일반 workspace는 polling 의존.

## Details

### 핵심 사양 (Tech Round 1)

- **공식 URL**: https://developers.notion.com
- **Rate limit**: 3 req/sec average
- **Webhook**: enterprise plan에서만 가능한 것으로 **추정(검증 필요)** — [Notion API changelog](https://developers.notion.com/changelog) 확인 필요
- **인증**: integration token (workspace 단위) + user_id 매핑. **integration이 페이지 소유권을 부여받아야** 코멘트 읽기 가능.
- **첨부 한계**: 5MB (non-enterprise). 광고 리포트 XLSX/PDF는 일반적으로 5~20MB → 초과 시 외부 스토리지 presigned URL 필요.
- **SLA**: 명시적 SLA 없음 (Tech 관측).

### 트리거 메커니즘 옵션

1. **코멘트 polling**: 1~5분 주기 폴링. Rate limit에 묶임. NFR 응답시간(120s)을 위협 가능.
2. **DB row 추가 폴링**: 코멘트보다 효율적(DB 폴링이 적은 호출). Tech 권고.
3. **공식 webhook**: enterprise plan 필요 — 비용 검토 필수.

### 비용

- API 자체 무료 (workspace plan에 종속).
- enterprise plan 비용 별도 (검증 필요).

### 마이그레이션 리스크

- **공식 webhook 미지원 → polling 의존 → API 정책 변경 시 전체 영향.**
- Build vs Buy: **Build** 권고 (Notion 봇 직접 구현).

## Risks Mentioned

- [[wiki/risks/risk-notion-realtime-gap]] — 실시간 봇 채팅 불가, latency 30s+
- [[wiki/risks/risk-governance-and-compliance]] — Notion 페이지 권한 상속 사고, 미국 서버 데이터 이전
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]] — 5MB 첨부 한계로 인한 우회 로직

## Channel Adapter 인터페이스

[[wiki/concepts/ux-design-principles]] "요청 채널 == 회신 채널" 원칙에 따라:
- 입력: 코멘트 또는 DB row 트리거 폴링
- 출력: 같은 페이지/DB row에 첨부 또는 presigned URL 코멘트 회신

## Sources

- rounds/round-1-tech.md (전체 사양)
- rounds/round-1-user.md (코멘트 UX 어색함)
- rounds/round-1-devil.md (실시간 채팅 불가 강조)

## Related

- [[wiki/entities/discord-api]]
- [[wiki/entities/data-source-and-storage]]
- [[wiki/risks/risk-notion-realtime-gap]]
- [[wiki/concepts/kpi-channel-scorecard]] (sub-axis 1·3 채점 대상)

## History

- Round 1: 초안 (Tech); UX 어색함 보강 (User); 실시간 한계 강조 (Devil)
