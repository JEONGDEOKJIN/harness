---
title: 데이터 소스 + 스토리지 + 가공 엔진 (백엔드 파이프라인)
category: entity
created_round: 1
last_updated_round: 1
status: active
---

# Data Source + Storage + Processing Engine

## Summary

본 PRD 범위 밖이지만 채널 인터페이스가 호출하는 백엔드 의존성. Tech가 가정·권고한 구성. **실제 가공 로직은 [[wiki/concepts/moscow-priorities]] W1로 분리** — 본 PRD에서는 진입점·인터페이스만 정의.

## Details

### Data Source — Meta Ads API (추정)

- **추정 근거**: PARA 컨텍스트가 GM 광고 보고서 자동화.
- **사양**: Marketing API rate limit per app. **Token 60일 만료 → refresh 자동화 필수**.
- **비용**: 무료. 광고 계정 접근 권한 분리 작업 인건비.
- **검증 필요**: Meta 외 Google/Naver 광고 통합 여부 (User: 다국적 광고 플랫폼 통합).

### Storage — Cloudflare R2 (Lease 권고)

- **선택 이유**: 무료 egress, presigned URL 지원, 월 ~5 USD.
- **대안**: GCS, S3 (동일 패턴, 비용 더 높음).
- **보안**: presigned URL TTL 15분~1시간. IP 화이트리스트 없음 → 링크 유출 시 누구나 다운로드 가능.
- **권고**: 민감 데이터(광고 ROAS·매출)이면 **short TTL + 1회 다운로드 토큰**.

### Processing Engine — Python on Cloud Run (Build 권고)

- **자유도 최대, 운영 부담 中**
- phase2 자산 80% 재사용 가정.
- 대안:
  - n8n (Buy ~20 USD/월, 워크플로우 가시화)
  - Apps Script (Lease 무료, 6분 timeout)
  - Claude Code SDK headless (현 환경 자산 활용, 토큰 비용)

### Job Queue (비동기 처리)

- Cloud Tasks 또는 Redis 권고. **동기 응답 절대 금지** (리포트 생성 30초~수분).
- 흐름: trigger 수신 → Job Queue → Worker가 데이터 fetch + 가공 + 파일 생성 → Channel Adapter가 전달.

## Boundary Definition (scope creep 방지)

- **본 PRD 책임**: 트리거 수신 → Job Queue 진입점만 정의. **데이터 페치/가공 로직은 모듈 외부** (CEO 권고 sub-axis 7 "데이터 페치 모듈화" NFR로 강제).
- **본 PRD 외 책임**: 실제 가공 로직, 다국적 광고 플랫폼 통합, NLU 의도 분류 고도화.

## Risks

- [[wiki/risks/risk-governance-and-compliance]] — Meta Ads ToS, 데이터 거버넌스 부서 사전 승인
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]] — Devil의 scope creep 경고

## Sources

- rounds/round-1-tech.md (전체 구성)
- rounds/round-1-ceo.md (모듈화 NFR 권고)
- rounds/round-1-devil.md (scope creep 경고)
- rounds/round-1-pm.md (W1 위임)

## Related

- [[wiki/entities/notion-api]]
- [[wiki/entities/discord-api]]
- [[wiki/concepts/moscow-priorities]]
- [[wiki/visions/vision-moonshots]] (Moonshot 2 횡적 확장)

## History

- Round 1: 초안 (Tech); 모듈화 권고 (CEO); scope 경계 강조 (PM, Devil)
