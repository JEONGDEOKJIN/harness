# Round 2 — Tech Lead Perspective

## Topic Restatement

R1에서 conditional 합의 후, Moderator 인터럽트로 받은 사용자 답변 4개에 기반하여 R2 재구성. 이제 본 NOT의 책임은 **명확히 좁아짐**:

- **phase1 (Python 가공 스크립트)**: 본 PRD 범위 밖. raw 5종 → FINALRESULT 1종 변환. 별도 진행.
- **phase2 (본 PRD 책임)**: "팀장님이 자연어로 요청 → phase1 호출 → FINAL XLSX(151KB)를 채널에 첨부 회신"의 **트리거·전달 인터페이스 단일 채널**.
- **결정 1순위**: 거버넌스/이상론 아님 → **개발 공수**.
- **모델**: pull-only 확정. 자동 스케줄링 폐기.

따라서 R2 Tech의 결과물 = ① 3 채널 개발 공수 1d 정량 견적, ② phase1↔phase2 인터페이스 사양, ③ R1 risk 재평가, ④ 1순위 채널 권고.

## Architecture Outline

확정된 단순 구조(자동 스케줄링 제거 + 첨부 우회 제거 + 단일 채널):

```
[Channel SDK]
   ↓ (trigger: slash command / DB row 추가 / 슬래시 명령)
[Trigger Listener] — 자연어/명령 파싱 + 사용자 권한 화이트리스트 검증
   ↓ (intent="report.latest")
[Subprocess Call] python phase1/run.py --output /tmp/FINAL.xlsx   (동기 또는 비동기)
   ↓ (exit code 0 + path)
[Channel SDK] files_upload / blocks.file / message.send
   ↓
[ACK to user] "리포트 보냈어요" (5초 내)
```

핵심: **Storage layer 제거**(첨부 한계 모두 통과 → presigned URL 불필요), **Job Queue 옵션화**(phase1 실행 시간이 30s 이내면 동기, 초과 시 Cloud Run + ack 비동기). 채널별 차이는 ① SDK·인증, ② 트리거 메커니즘(WebSocket vs polling vs Events API), ③ 첨부 API 함수 시그니처뿐.

## Functional Implications

### A. **3 채널 개발 공수 견적 (1d 단위, phase2 단독 책임 한정)**

**가정**: 1인 풀타임 시니어 엔지니어, Python 환경, phase1 산출물(FINAL XLSX) 이미 준비. 0.5d = 반나절, 1d = 1영업일.

| 작업 단계 | Slack | Notion | Discord |
|---|---|---|---|
| (1) 트리거 인식 인프라 | **0.5d** — slash command + Events API webhook (bolt-python SDK, 공식 docs 그대로) | **2.0d** — webhook 미지원(공식 일반 plan 한정), **DB row 폴링 로직** 직접 구현 + rate limit 3 req/sec 회피 + dedup | **0.5d** — slash command + Gateway WebSocket (discord.py interactions, 표준 패턴) |
| (2) 인증 + 사용자 매핑 | **0.5d** — workspace 단위 OAuth, `user_id` → 화이트리스트 1줄 매핑 | **1.0d** — integration token 발급 + **각 페이지 share 수동 부여** 절차 정립 + workspace member ID 매핑 | **0.5d** — bot token + guild 단위 role 1개 부여, snowflake ID 매핑 1줄 |
| (3) 파일 첨부 출력 (151KB XLSX) | **0.5d** — `files_upload_v2` 한 줄. 1GB 한계 여유 | **0.5d** — `PATCH /v1/blocks/{block_id}/children` + file block. 5MB 한계 안 (151KB) | **0.5d** — `channel.send(file=discord.File(...))`. 25MB 한계 안 |
| (4) 봇 호스팅 + 배포 | **0.5d** — Cloud Run + 환경변수 + ngrok-less 공식 endpoint | **0.5d** — Cloud Run + cron-style polling worker(Cloud Scheduler 1분 주기) | **0.5d** — Cloud Run + 24/7 WebSocket 상시 연결 컨테이너 |
| (5) 자연어/슬래시 명령 파싱 | **0.5d** — slash `/report` + 자유 멘션 키워드 매칭(주간/월간/리포트) | **0.5d** — DB row의 "유형" 컬럼을 select(주간/월간) → 자연어 불필요 / 자유 코멘트는 v2 | **0.5d** — slash `/report` + 멘션 키워드 매칭. v1은 슬래시 우선 |
| **합계** | **2.5d** | **4.5d** | **2.5d** |

**견적 근거 (한 줄씩)**:

- **Slack (1)** = `app.command("/report")` 1 데코레이터 + Events API URL verify. 공식 quickstart 그대로.
- **Slack (2)** = `event['user']` 직접 추출 + 사내 LDAP 미연동이라도 화이트리스트 한 줄.
- **Slack (3)** = `client.files_upload_v2(file=path, channels=ch)` 한 줄. 1GB 한계.
- **Slack (4)** = Bolt가 FastAPI 핸들러 제공, Cloud Run 1 컨테이너로 충분.
- **Slack (5)** = slash 명령 + 옵션 파라미터 `weekly|monthly`로 1단계 모호성 제거.

- **Notion (1)** = 공식 webhook은 **enterprise 한정**(R1 검증 결과). 일반 plan은 **DB 폴링 강제** → Cloud Scheduler 1분 트리거 + Notion API `databases/{id}/query`로 신규 row 비교 + 멱등성 위한 last_seen_id 영속 저장 + rate limit 회피 backoff. 이 4개 sub-task가 1.5d 추가.
- **Notion (2)** = integration token 자체는 1줄. 그러나 **팀장이 매번 새 페이지 만들 때마다 integration share 부여**라는 **운영 절차**가 학습/문서화 필요. 0.5d는 절차 문서 작성.
- **Notion (3)** = REST API의 file block 첨부는 외부 URL만 가능 → **자체 호스팅 임시 파일 서버** 필요 가능성 있으나, R2 사용자 답변에 따르면 첨부 한계 내(151KB)이므로 file block의 `external` 타입 + 짧은 TTL R2 presigned URL을 임시로 끼워넣으면 0.5d. **단 이게 Notion의 숨은 비용**.
- **Notion (4)** = Cloud Run + Cloud Scheduler(1분 주기 trigger). 호스팅 자체는 동일하지만 polling worker가 추가.
- **Notion (5)** = DB row의 select 컬럼이 자연어를 대체. 자유 코멘트는 polling으로 1분 latency 누적되어 NFR 위협.

- **Discord (1)** = `client = discord.Bot()` + `@bot.slash_command()`. Gateway 자동 관리.
- **Discord (2)** = `interaction.user.id` 추출 + 화이트리스트 1줄. guild role 부여는 GUI 1분.
- **Discord (3)** = `discord.File(path)` 객체 첨부. 25MB 한계 안.
- **Discord (4)** = Cloud Run에서 WebSocket 상시 연결 필요(SSE 서버 컨테이너) → CPU always-on 옵션 필수. 비용 ↑ 미미.
- **Discord (5)** = Slack과 동일.

### B. 샘플 파일(FINALRESULT-6, 151KB, 4시트, 수식 400개) 검증

- **3 채널 모두 단순 binary 첨부**: HTTP multipart/form-data로 XLSX 바이트 그대로 업로드. **수식 보존이 깨질 위험 = 0**. 채널은 파일 내용을 파싱·렌더링하지 않음.
- **단, 채널 내장 프리뷰는 다름**:
  - Slack: XLSX inline preview = 1번째 시트 표만 보여줌. 수식은 결과값으로 표시(보존 자체는 OK).
  - Notion: XLSX preview 없음 → 다운로드 강제.
  - Discord: XLSX preview 없음 → 다운로드 강제 (Nitro면 약간).
- **결론**: 첨부 자체는 무손실. **다운로드 후 openpyxl·Excel·LibreOffice에서 열 때만 수식 동작 보장**.

**phase1 ↔ phase2 호출 인터페이스 (제안)**:

```
1. 트리거 수신 (Slack/Notion/Discord SDK)
2. Trigger Listener가 intent 파싱 → {type: "report.latest", user_id: ..., ts: ...}
3. subprocess.run(["python", "phase1/run.py",
                  "--type", "monthly",
                  "--out", "/tmp/report_{ts}.xlsx"])
   - 표준 raw 5종은 phase1 내부에서 fetch(또는 사전 디렉터리에서 읽기)
   - HANDOFF.md 168행의 RULE 4개·매핑 그대로 적용
   - exit code != 0 → 채널에 "데이터 fetch 실패" ack
4. 결과 경로 → channel SDK files_upload
5. 사용자에게 "{파일명} 보냈어요" 1줄 메시지
```

**경계 조항**: phase1 스크립트는 본 PRD가 호출만 함. phase1 내부 변경(RULE 수정, 매핑 변경)은 별도 task. phase1이 30s 이내 종료 못 하면 Cloud Tasks 도입 검토(현 단계 보류).

### C. R1 risk 재평가 (4개)

- **R1 (Notion webhook 부재 → polling latency)**: **여전히 H/H**
  - 1분 폴링 주기 + Notion API 3 req/sec rate limit + Cloud Scheduler 정확도 ±10s.
  - NFR p95 < 120s 충족 여부: **간신히 충족(약 60~90s 예상)**. 단 false negative(rate limit 도달 시 polling 누락) 시 다음 주기까지 대기 = **180s 가능**.
  - 결론: **Notion이 NFR을 가까스로 만족**. 사용자 체감 latency는 Slack/Discord 대비 명확히 떨어짐.

- **R2 (거버넌스)**: **H/M → L/M으로 강등**(사용자 답변 반영)
  - 단, **개보법(PIPA) 권고는 유지**: 광고 raw 데이터에 사용자 식별 정보 포함 시 미국 서버 이전 동의 필요. Notion/Discord = 미국 서버.
  - FINAL XLSX의 4시트 중 "지원자목록"이 식별 정보를 포함할 가능성 → **사용자에게 확인 필요**(다음 라운드 의제로).
  - Slack은 한국 region 있으나 default us-east. 동일 우려.
  - 결론: 차단 변수 아님. 단 RECORD에 컴플라이언스 권고 명시.

- **R3 (자연어 모호성)**: **부분 해소**
  - slash 명령(`/report weekly`)이 우선이면 모호성 ≈ 0.
  - 자유 자연어("주간 보고서 보내줘")는 v2 또는 키워드 화이트리스트로 한정.
  - User Round 2에서 자연어 변형 5~10개 수집되면 정확도 재평가.

- **R4 (scope creep + pull/push)**:
  - **pull 확정 = scope creep 50% 해소.**
  - phase1 분리 = scope creep 추가 30% 해소.
  - **남은 위험 = multi-channel 추상화**. v1은 **단일 채널만** 구현. multi-channel adapter는 v2 또는 reject.

- **신규 R8 (R2 신설)**: **Notion file block 외부 URL 강제** 우려
  - Notion REST API의 file block은 file content 직접 업로드 미지원, 외부 HTTPS URL만 허용(추정·검증 필요).
  - 만약 정확하면 Notion 첨부 = 자체 임시 호스팅 필수 → **Notion (3) 견적 +1.0d 가능**.
  - 결론: **Notion PoC 0.5d로 확인 후 견적 보정** 필요. 현재 견적은 낙관적.

### D. 운영 부채 명시

| 채널 | 24/7 oncall | 백업 주기 | 비용/월 |
|---|---|---|---|
| Slack | 업무시간만 | 트리거 로그 30일 | 무료 (workspace 별도) |
| Notion | polling worker 24/7 (실패 시 알림만) | 동일 + last_seen_id 영속 | 무료 (workspace 별도) + Cloud Scheduler ~1 USD |
| Discord | WebSocket 24/7 (재연결 자동) | 동일 | 무료 + Cloud Run always-on ~3 USD |

3 채널 모두 운영 부채는 **현실적**. Notion만 polling worker 신뢰성에 +0.5d 검증.

## Non-Functional Requirements (R2 갱신)

| 항목 | 요구치 | 채널별 충족도 |
|---|---|---|
| 응답시간 | trigger ack p95 < 5s, 리포트 전달 p95 < 120s | **Slack/Discord 여유 충족** / **Notion 가까스로 충족(60~180s 분포)** |
| 가용성 | 업무시간(평일 09~19시 KST) 99.5% | 3 채널 모두 충족 |
| 보안 | bot/integration token = KMS/Secret Manager 보관, 채널 권한 감사 월 1회 | 3 채널 동일 적용 |
| 확장성 | 동시 요청 ≤ 5 (현재) / 100 (1년 후) | 3 채널 모두 SDK 차원 무료 처리 |
| 관찰가능성 | trigger 수신·intent·phase1 exit code·첨부 완료 4단계 로그 30일 | 3 채널 동일 적용 |
| 개발 공수 | **본 R2의 1순위 기준** | Slack 2.5d / Notion 4.5d / Discord 2.5d |

## External Dependencies (R2 변경분)

- **Notion API**: webhook 일반 plan 미지원 = R2에서도 변동 없음. **Build vs Buy vs Lease**:
  - Build (polling worker 직접): 채택. 위 견적의 1.5d 포함.
  - Buy (n8n/Zapier Notion connector): Zapier "Notion New Database Item" 트리거 = 월 ~20 USD + polling latency는 동일. 견적 단축 효과 미미.
  - Lease (enterprise plan webhook): **월 ~20 USD/user 추가** (Notion enterprise pricing). 1인 기준 정당화 안 됨.
  - 결론: **Build**.
- **Discord API**: 변동 없음. **Build**(discord.py).
- **Slack API**: 변동 없음. **Build**(bolt-python).
- **phase1 Python 스크립트**: subprocess 호출 인터페이스만 합의. 산출물 경로·exit code 표준화 필요(다음 라운드 의제).
- **호스팅 (3 채널 공통)**: Cloud Run(Lease). 월 ~3~5 USD.

## Technical Risks (R2 현황)

| ID | 리스크 | 영향 | 완화 | severity 변동 |
|---|---|---|---|---|
| R1 | Notion polling latency | NFR p95 위협 | DB row select 컬럼 트리거 + 1분 주기 | H/H → H/M (NFR 가까스로 충족) |
| R2 | 거버넌스·컴플라이언스 | 차단 → 권고 | KMS + 식별정보 시트 동의 확인 | M/H → L/M (사용자 답변) |
| R3 | 자연어 모호성 | 오탐 | slash 명령 우선, 자유 자연어 v2 | M/M → L/M |
| R4 | scope creep | 일정·범위 폭주 | pull 확정 + phase1 분리 + v1 단일 채널 | H/H → L/M |
| R5 | 단일 사용자 의존 | 팀장 휴가 시 무력화 | 화이트리스트 다인화 | M/L 유지 |
| R6 | raw 데이터 누출 | 광고 성과 외부 노출 | 첨부 한계 통과 → presigned URL 제거. 채널 권한 감사 | M/M → L/M |
| R7 | Bot 24/7 oncall | 운영 부담 | 업무시간 운영 + 실패 시 알림만 | M/L 유지 |
| **R8 (신규)** | **Notion file block 외부 URL 강제** | Notion 견적 +1d 가능 | PoC 0.5d로 확인 | **M/M (신규)** |

## Response to Other Agents

- **CEO Vision**: "어디서든 자연어로 부른다" = v1 단일 채널로 단계 검증. CEO Vision 약화 아님 — v2 확장 여지 유지. Moonshot "음성/모바일/카카오톡"은 **Out of Scope (v1)** 유지.
- **PM (KPI-7)**: 본 견적 표가 sub-axis 4("개발+운영 공수") 채점의 raw data. Slack 2.5d / Notion 4.5d / Discord 2.5d. **Slack ≈ Discord, Notion +80% 비싸다**.
- **User**: Notion polling latency는 **체감으로 명확히 느려진다**(60~90s vs Slack/Discord 5s). User Story 채점에 반영 요청.
- **Devil**: R8 신규 발굴은 Tech가 자기검증한 것. Devil의 "단순함에 매몰 위험" 비판에 미리 대응. 단, **단순함 자체가 reject 사유는 아님** — 사용자가 명시한 1순위 기준은 "개발 공수 적은 것".

## Recommended Channel (1순위 권고)

**견적 + risk 종합 정량 비교표**:

| 채널 | 개발 공수 | NFR latency | 첨부 한계 여유 | 운영 부채 | 거버넌스 | **종합** |
|---|---|---|---|---|---|---|
| **Slack** | 2.5d | 여유 충족 (< 5s) | 1GB ≫ 151KB | 업무시간만 | 동일 | **2.5d, 위험 최소** |
| Discord | 2.5d | 여유 충족 (< 5s) | 25MB ≫ 151KB | WebSocket 24/7 (재연결 자동) | 게이밍 인식 | 2.5d, 사용자 익숙도 risk |
| Notion | 4.5d (+R8 PoC 0.5d) | 가까스로 충족 (60~180s) | 5MB ≫ 151KB | polling worker 24/7 | 동일 | 4.5~5.5d, latency risk |

### 1순위 권고: **Slack**

- 본 NOT의 주제는 "Slack 말고 다른 채널은 없나"였으나, **사용자가 "개발 공수가 가장 적은 걸 추천"이라 명시**한 결정 기준에 따라 정직하게 평가하면 **Slack이 동률 1위(2.5d) + R8 같은 미지 변수 없음**.
- Discord도 동일 2.5d이나 **GM/광고 업무 도구로서의 정착도 검증 없음**(R1 User+Devil 지적). 사용자 답변에 "Discord 사용 중"이 없었으므로 **신규 학습 비용**이 잠재.
- **최종 권고 형식**: "Slack(2.5d, risk 최소) 또는 Discord(2.5d, 사용자 익숙도 확인 필요). Notion은 +80% 공수 + latency 열위로 보류."

### 2순위 권고: **Discord** (Slack 거버넌스 차단 시 fallback)

- 사용자가 "Slack은 안 쓴다"고 명시하면 Discord. 단 다음 라운드에 "Discord 업무 사용 중인지" 확인 1줄 필요.

### 권고에서 제외: **Notion**

- 견적이 80% 비싸고, NFR latency 충족이 가까스로, 신규 R8 미지 변수까지.
- 단 "팀장이 이미 Notion에 상주한다" + "1분 polling 허용 가능"이면 재고려 여지.

## Out of Scope (R2 재확인)

- 멀티채널 동시 운영, 자동 스케줄링(push), LLM 기반 자유 자연어, 음성/모바일/카카오톡, presigned URL 분기 로직, phase1 가공 로직 변경.

## VOTE: agree

## RATIONALE

R1 conditional의 3개 차단 이슈 모두 R2 진입 시 해소됨:

1. **Notion webhook 검증**: 일반 plan 미지원 확인 → polling 1.5d 견적 반영.
2. **거버넌스 가설**: 사용자가 차단 변수 아님 명시 → L/M 강등.
3. **데이터 소스·가공 엔진**: phase1 분리 + 첨부 한계 통과로 명확.

추가 산출물:
- 3 채널 개발 공수 1d 단위 정량 견적표 완성 (Slack/Discord 2.5d, Notion 4.5d).
- 1순위 채널 = **Slack** (개발 공수 동률 + risk 최소). 2순위 Discord, Notion 보류.
- phase1↔phase2 인터페이스 subprocess 호출 패턴 합의.

남은 변수 = ① R8 (Notion file block 외부 URL 검증, 0.5d PoC), ② "지원자목록" 시트 개인정보 포함 여부 사용자 확인, ③ Discord/Slack 업무 사용 중 여부 사용자 확인 — 모두 **conditional 사유는 아니다**(다음 라운드 의제로 충분).

Devil이 "Slack 권고는 본 NOT의 주제를 부정"이라 반박할 가능성 있음. 그러나 **사용자가 "개발 공수 1순위" 결정 기준을 명시**한 이상 정직한 견적이 곧 답. Tech는 비전을 충족시키되 거짓 견적은 거부.
