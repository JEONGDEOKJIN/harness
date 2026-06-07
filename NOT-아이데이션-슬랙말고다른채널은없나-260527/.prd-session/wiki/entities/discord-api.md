---
title: Discord API (트리거 후보 채널 #2)
category: entity
created_round: 1
last_updated_round: 1
status: active
---

# Discord API

## Summary

Discord 공식 API. 본 PRD에서 **자연어 트리거 인식과 파일 회신**의 후보 채널 #2. Slash Command + WebSocket gateway 기반 푸시 모델로 [[wiki/entities/notion-api]] 대비 실시간성 우수. 단 **회사 보안 정책 차단 위험**이 가장 큰 미해결 변수.

## Details

### 핵심 사양 (Tech Round 1)

- **공식 URL**: https://discord.com/developers/docs
- **트리거**: Slash Command (`/report weekly`) 또는 봇 멘션 + MESSAGE_CONTENT intent
- **연결**: WebSocket gateway 상시 연결 → 푸시 (polling 불필요)
- **인증**: bot token + 사용자 snowflake ID 매핑 테이블. 길드(서버) 내 역할 기반 ACL 가능.
- **첨부 한계**: 25MB 일반 / 50~100MB Nitro
- **SLA**: 명시적 SLA 없음. Gateway WebSocket 안정성은 경험상 높음 (Tech 관측).
- **SDK**: discord.py, discord.js 등 성숙.

### 비용

- API 무료. Nitro 첨부 확장 시 사용자당 ~10 USD/월.
- Bot hosting: 자체 (Cloud Run/Vercel/Lambda) 또는 self-host. 24/7 운영 시 [[wiki/risks/risk-scope-creep-and-pull-vs-push]] 참조.

### 마이그레이션 리스크

- 낮음. SDK 성숙, 표준 OAuth.
- Build vs Buy: **Build** 권고.

## UX 강점 (User Round 1)

- 채팅 메시지에 파일 그대로 첨부 → 모바일에서 탭 한 번에 다운로드.
- UX 측면에서 Notion보다 부드러움.

## 거버넌스 우려 (Devil + User Round 1)

- **광고 GM 팀이 Discord를 업무용으로 쓰는가?** 검증 없음 → "다른 곳을 보니"라는 호기심 동기일 가능성.
- 게이밍/커뮤니티 인식 → 회사 보안 정책 차단 가능성.
- 디스코드 계정 = 개인 이메일 종속 흔함 → 팀장 퇴사 시 보고서 히스토리 거버넌스 이슈.
- 회사 계정 발급·앱 설치·서버 가입 = 팀장 1명 기준 30분~1시간 학습 비용.

## Channel Adapter 인터페이스

- 입력: 슬래시 명령 또는 멘션 메시지 webhook
- 출력: 같은 채널에 파일 첨부 또는 presigned URL 메시지 회신

## Sources

- rounds/round-1-tech.md (전체 사양)
- rounds/round-1-user.md (UX 강점 + 거버넌스 우려)
- rounds/round-1-devil.md (업무용 사용 검증 부재)
- rounds/round-1-pm.md (KPI-7 채점 대상)

## Related

- [[wiki/entities/notion-api]]
- [[wiki/risks/risk-governance-and-compliance]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/concepts/ux-design-principles]]

## History

- Round 1: 초안 (Tech, User); 거버넌스 비판 (Devil)
