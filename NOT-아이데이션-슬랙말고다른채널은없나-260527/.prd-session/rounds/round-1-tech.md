# Round 1 — Tech Lead Perspective

## Topic Restatement

팀장님이 "어딘가"에서 자연어로 "주간 보고서 보내줘"라고 하면, 시스템이 그 의도를 캡처하여 광고 성과 리포트(raw → 가공 산출물)를 해당 채널로 전달한다. Slack 외 대안으로 **Notion**, **Discord**를 검토. 본 라운드는 PRD 11개 섹션 초안을 채널 대안 관점에서 기술적으로 가능/합리성 판정.

## Architecture Outline

3-tier 비동기 구조가 불가피: **(1) Channel Adapter Layer**(Notion/Discord webhook 또는 polling) → **(2) Intent Router & Auth**(자연어 → "주간 리포트 생성" intent + 사용자 권한 확인) → **(3) Report Pipeline**(데이터 소스 fetch → 가공 → 파일 생성 → 채널별 전달 전략 분기). 채널마다 SDK·인증·첨부 제약이 다르므로 **Channel Adapter는 plug-in 인터페이스**로 추상화하고, Pipeline은 채널 무관 산출물(XLSX/PDF + presigned URL)을 생성하도록 설계. 동기 응답은 ack만, 실제 리포트는 비동기 push.

## Functional Implications

- **F1. 트리거 인식 (자연어 캡처)** — 복잡도 **M**
  - Notion: 페이지/DB 코멘트 변경 감지가 핵심. **공식 webhook은 2024년 기준 enterprise 한정**(추정·검증 필요, [Notion API changelog](https://developers.notion.com/changelog) 확인 필요). 일반 워크스페이스는 **polling 불가피** → 1~5분 주기 폴링, API rate limit(3 req/sec average)에 묶임.
  - Discord: **Slash Command** 또는 **봇 멘션 + MESSAGE_CONTENT intent**가 공식. WebSocket gateway 상시 연결 → 푸시. 자연어 파싱 불필요한 슬래시 명령(`/report weekly`)이 가장 견고.
  - 자연어 NLU(예: "보내줘", "달라", "뽑아줘")는 LLM 호출 또는 키워드 매칭. 모호도 → 키워드 매칭(주간/월간/리포트) + 화이트리스트 사용자로 1차 한정 권장.

- **F2. 인증/권한** — 복잡도 **M**
  - Notion: integration token(workspace 단위) + user_id 매칭. **integration이 페이지 소유권을 부여받아야** 코멘트 읽기 가능 → 팀장님 페이지에 사전 share 필수.
  - Discord: bot token + 사용자 snowflake ID 매핑 테이블. 길드(서버) 내 역할 기반 ACL 가능.
  - **공통**: 사용자ID → 사내 신원(팀장님)으로 매핑하는 별도 테이블 필요. SSO/IDP 미연동이면 수동 등록.

- **F3. 파일 전달** — 복잡도 **S~M**
  - Notion: **5MB 첨부 제한**(non-enterprise, [Notion file limits](https://www.notion.so/help/files-images-and-media)). XLSX·PDF 크기 초과 시 외부 스토리지(GCS/S3 presigned URL) 링크 첨부로 우회. 단 링크 클릭 추적 어려움.
  - Discord: **25MB 일반 / 50~100MB Nitro**. 광고 리포트는 일반적으로 5~20MB이므로 직접 첨부 현실적. CDN 캐시되어 응답 빠름.
  - 보안: presigned URL은 만료시간 15분~1시간, IP 화이트리스트 없음 → 링크 유출 시 누구나 다운로드 가능. 민감 데이터면 short TTL + 1회 다운로드 토큰 권장.

- **F4. raw → 가공 파이프라인** — 복잡도 **L**
  - 데이터 소스 가정(검증 필요): **Meta Ads API**(광고 raw), **Google Sheets/Drive**(중간 산출물), **BigQuery 가능성 낮음**(소규모 추정).
  - 가공 엔진 옵션: ① Python script + pandas + openpyxl(자유도 최대, 운영 부담 中) / ② **n8n**(워크플로우 가시화, self-host 필요) / ③ **Apps Script**(Sheets와 친화적, 시간 제약 6분/실행) / ④ **Claude Code SDK headless**(현 환경 자산 활용, 토큰 비용 발생). PARA 컨텍스트의 phase2 선행 작업이 있으니 phase2의 가공 로직 재사용이 필수.
  - 트리거 → 실행: trigger 수신 → Job Queue(예: Cloud Tasks/Redis) → Worker가 데이터 fetch + 가공 + 파일 생성 → Channel Adapter가 전달. **동기 응답 절대 금지** (리포트 생성 30초~수분 소요 가정).

- **F5. Slack 배제 이유 검증** — 복잡도 **S**
  - 사용자 입력에 명시적 근거 없음 → **가설 검증 필수**. 후보 가설:
    - (a) 회사 Slack workspace 부재 또는 free tier 제한(메시지 히스토리 90일).
    - (b) 팀장님 개인 선호(Notion/Discord 상주).
    - (c) Slack app 설치 거버넌스 장벽(IT 승인 필요).
  - **(c)면 Notion integration·Discord bot도 동일 거버넌스 적용 가능성 높음** → 채널 변경이 문제 해결이 안 됨. CEO 비전과 무관하게 **Tech가 가장 먼저 확인할 검증 항목**.

## Non-Functional Requirements

| 항목 | 요구치 | 근거 |
|---|---|---|
| 응답시간 | trigger ack p95 < 3s, 리포트 전달 p95 < 120s | 자연어 트리거 후 사람의 인내 한계. 30초 초과 시 "받았어요" ack 푸시 필수. |
| 가용성 | 업무시간(평일 09~19시 KST) 99.5% | 리포트 요청 빈도 낮음(주 1~3회) → SLA 9999 불필요. 단 월요일 아침 피크 대비. |
| 보안 | 광고 raw·매출 데이터 = 내부 기밀. 채널 외부 유출 금지. presigned URL TTL ≤ 1h. | 광고 ROAS·매출 노출 시 비즈니스 영향. GDPR/개보법 대상은 아니나 사내 정보보안 정책 준수. |
| 확장성 | 동시 요청 ≤ 5 (현재) / 100 (1년 후) | 팀장님 1명 → 팀 전체 확산 시나리오. Job Queue 도입으로 수평 확장 보장. |
| 관찰가능성 | trigger 수신 / 권한 실패 / 파이프라인 단계별 로그 100% 보존 30일 | 장애 시 어디서 실패했는지 분 단위 추적 필요. structured logging + trace id. |
| 비용 | 월 운영비 < 50 USD (자체 호스팅 제외 SaaS 비용) | 1인 사용 단계. Notion/Discord API 무료, presigned URL 스토리지·LLM 호출이 변동비. |

## External Dependencies

- **Notion API** (https://developers.notion.com)
  - SLA: 명시적 SLA 없음(추정·검증 필요). Rate limit 3 req/sec avg.
  - 비용: 무료 (workspace plan에 종속).
  - 마이그레이션 리스크: **공식 webhook 미지원 → polling 의존 → API 정책 변경 시 전체 영향**. Build vs Buy: **Build** 권고(Bot 직접 구현).
- **Discord API** (https://discord.com/developers/docs)
  - SLA: 명시적 SLA 없음. Gateway WebSocket 안정성은 경험상 높음.
  - 비용: 무료. Nitro 첨부 확장 시 사용자당 ~10 USD/월.
  - 마이그레이션 리스크: 낮음. SDK 성숙(discord.py, discord.js). **Build** 권고.
- **데이터 소스 (Meta Ads API)** — 추정
  - SLA: Meta Marketing API rate limit per app 적용. Token 60일 만료 → refresh 자동화 필수.
  - 비용: 무료. 단 광고 계정 접근 권한 분리 작업 인건비 발생.
- **파일 스토리지** (GCS/S3/Cloudflare R2) — Build vs Buy vs Lease
  - **Lease(R2)** 권고: 무료 egress + presigned URL 지원, 월 ~5 USD.
- **가공 엔진**
  - Build(Python on Cloud Run): 자유도 최대, 운영 부담 中
  - Buy(n8n cloud): 월 ~20 USD, 워크플로우 가시화
  - Lease(Apps Script + Sheets): 무료, 6분 timeout·디버깅 난이도 中
  - **현 단계: Build(Python) 권고** (phase2 자산 재사용).

## Technical Risks

- **R1. Notion webhook 부재** | 영향: 트리거 latency 최대 5분, polling rate limit 도달 시 false negative | 완화: Notion 페이지 변경 대신 **Notion DB row 추가**를 트리거로 (DB 폴링이 더 효율적). 또는 enterprise plan 비용 검토.
- **R2. 첨부 파일 크기** | 영향: Notion 5MB 초과 시 전달 실패 | 완화: presigned URL 표준화. 모든 채널 동일 링크 방식으로 통일(첨부 vs 링크 정책 분기 제거).
- **R3. 자연어 모호성** | 영향: "보고서" 단어가 다른 맥락에서 오탐 → 잘못된 리포트 생성/리소스 낭비 | 완화: **슬래시 명령(`/주간보고서`) 강제** 또는 **사전 정의 키워드 화이트리스트**. 자유 자연어는 v2로.
- **R4. 인증 거버넌스** | 영향: 회사 IT가 Notion integration·Discord bot 설치를 금지하면 전체 무력화 | 완화: **Round 1 종료 전 사용자에게 직접 확인 요청**(거버넌스 가설 검증). Tech가 일정 산정 전 차단 이슈.
- **R5. 단일 사용자 의존(팀장님)** | 영향: 팀장님 휴가/이직 시 트리거 채널 ID 무효 | 완화: 사용자 ID 매핑 테이블 + 화이트리스트 다인화.
- **R6. raw 데이터 누출** | 영향: presigned URL 또는 채널 첨부가 외부 공유되면 광고 성과 누출 | 완화: URL TTL ≤ 1h, 채널 권한 감사 로그 월 1회 리뷰.
- **R7. 운영 부채** | 영향: Bot 24/7 상주 시 oncall 필요 | 완화: 업무시간 only 운영, 실패 시 사용자에게 알림만 + 다음 영업일 재시도.

## Response to Other Agents

- **CEO Vision (가정)**: "어디서든 자연어로 부르면 받는다"는 매력적이나, **자연어 자유도 ↑ = 오탐 비용 ↑**. v1은 슬래시 명령/키워드 매칭으로 한정, v2에서 LLM intent classifier 추가 권장. CEO 비전 자체는 valid, 단 단계 분리 필요.
- **PM 일정**: phase2(Slack)가 선행됐다면 **80%는 재사용 가능**(가공 파이프라인). 채널 어댑터만 신규 → 채널당 5~7 영업일 추정. 단 **Notion polling vs Discord push**는 동일 일정 적용 불가(Notion이 +2일 추가).
- **Devil(보안/규제)**: presigned URL TTL·채널 외부 유출·integration token 보관(KMS/Secret Manager 필수)에 Devil이 깊이 파고들 영역. Tech도 동의 — **Secret Manager 미사용 옵션은 reject**.
- **Designer/UX**: 슬래시 명령 vs 자연어 → UX가 자연어 선호할 가능성 高. Tech는 v1=슬래시·v2=자연어로 양보안 제시.

## Out of Scope (v1)

- 음성 트리거 (Siri/Google Assistant): 기술 가능하나 운영 부채 과다.
- Kakao Talk/Telegram: 한국 기업 환경에서 거버넌스 더 어려움(추정). Notion/Discord에 집중.
- 실시간 대시보드 임베드: 정적 파일 전달이 v1 스코프.

## VOTE: conditional

## RATIONALE

채널 대안(Notion/Discord) 자체는 기술적으로 실현 가능하나, **3개 차단 이슈가 해소되어야 agree 가능**:
1. **Notion webhook 지원 범위 검증** — 일반 workspace에서 webhook 가능한지 공식 문서 확인 필요. polling만 가능하면 latency NFR(p95 < 120s) 달성에 영향.
2. **거버넌스 가설 검증** — Slack을 빠뜨린 이유가 IT 거버넌스라면 Notion/Discord도 동일 차단 가능성. 사용자에게 직접 확인 요청(Round 2 의제).
3. **데이터 소스·가공 엔진 확정** — phase2 자산 인벤토리 공유 필요. Build/Buy/Lease 결정은 그 위에서.

위 3개가 Round 2에서 해소되면 agree로 전환. **PoC 스파이크 권고**: Notion DB 폴링 + Discord 슬래시 명령 각각 0.5일 spike로 latency·인증 실측.
