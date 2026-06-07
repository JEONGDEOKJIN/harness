---
title: R2 — 거버넌스 · 컴플라이언스 · 보안 정책 차단
category: risk
created_round: 1
last_updated_round: 1
status: active
severity: M/H
mitigation: 명확 (사전 컴플라이언스 체크)
priority: 2
---

# R2 — 거버넌스 · 컴플라이언스 · 보안 정책 차단

## Summary

Tech R4 + Devil #2의 통합 리스크. **Slack을 빠뜨린 이유가 회사 IT 거버넌스 차단이라면 Notion/Discord도 동일 차단 가능성** → 채널 변경이 문제 해결이 아님. 컴플라이언스(개보법, 광고 플랫폼 ToS, 정보통신망법) 측면의 잠재 노출도 함께.

## Details

### 거버넌스 차단 가설 (Tech R1 검증 항목)

- 회사 Slack workspace 부재 또는 free tier 제한 (히스토리 90일)
- 팀장 개인 선호 (Notion/Discord 상주)
- **Slack app 설치 거버넌스 장벽 (IT 승인 필요)** ← Tech가 가장 우려하는 시나리오
- (c)가 사실이면 Notion integration·Discord bot도 동일 차단 → **R2 사용자 직접 확인 필수**

### 컴플라이언스 위험 (Devil #2)

- **개인정보보호법(PIPA)**: 광고 보고서에 사용자 이메일·결제·CRM 식별자 포함되면 즉시 적용. Notion/Discord 업로드 시 **국외 이전(미국 서버) 동의 이슈**.
- **광고 플랫폼 ToS**: Meta/Google Ads 데이터의 third-party 채널(Discord 등) 재공개 제약 검토.
- **정보통신망법**: 봇 자동 송수신 시 자동화 시스템 고지 의무.

### 민감정보 처리

- 광고 KPI 집계치는 직접 식별정보 적음.
- 단 **세그먼트(예: "강남구 30대 여성 N명")**는 결합 식별 위험.
- Notion·Discord = 미국 서버 → 데이터 거버넌스 부서 사전 승인 필수.

### Edge Persona 권한 차단 ([[wiki/concepts/personas-secondary]])

- 노션 게스트/외부 협력자에게 코멘트 권한 미부여 가능
- Discord 회사 보안 정책상 설치 차단 가능 → Edge 시나리오 실패

### Tech 보안 권고 (필수)

- presigned URL TTL ≤ 1h
- Integration token → KMS/Secret Manager 보관 (옵션 아님)
- 채널 권한 감사 로그 월 1회 리뷰

## R2 액션 (해소 조건)

- **사용자에게 1순위 질문**: "회사 IT가 Notion integration, Discord bot 설치를 승인하나요? Slack은 왜 안 쓰셨나요?" — [[wiki/decisions/r1-conditional-and-r2-agenda]] OQ
- **PM**: 컴플라이언스 부서 사전 승인 절차를 타임라인에 명시
- **Tech**: Secret Manager 미사용 옵션 reject

## Responsibility 명세 (Devil)

- 봇 잘못 전송 → 의사결정 오류 발생 시 책임: 봇 개발자/데이터 출처/팀장 본인 중 누구?
- 봇 응답 누락 → 팀장 "받았다" 착각 → SLA 명시 없으면 거버넌스 사고
- 채널 운영사 장애 → 우리 책임 아님 명시 PRD 조항 필요

## Sources

- rounds/round-1-tech.md R4, R6 (거버넌스, 데이터 누출)
- rounds/round-1-devil.md (Devil #2 컴플라이언스)
- rounds/round-1-user.md (Edge 권한, 데이터 프라이버시)

## Related

- [[wiki/entities/notion-api]]
- [[wiki/entities/discord-api]]
- [[wiki/entities/data-source-and-storage]]
- [[wiki/concepts/personas-secondary]]
- [[wiki/decisions/r1-conditional-and-r2-agenda]]

## History

- Round 1: Tech R4·R6 / Devil #2 / User 데이터 프라이버시 — 3출처 통합
