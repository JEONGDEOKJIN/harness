# HANDOFF — phase3.5 슬랙 광고 보고서 봇

> 처음 본 사람을 위한 1장 인계서. **지금까지 정한 것 · 다음에 할 것 · 막힌 것**을 이 문서로 파악 가능.
> phase3(BigQuery→Excel 보고서 엔진)은 완성됨. 본 작업은 그 엔진을 **Slack에서 트리거·전달**하는 채널 인터페이스.

| 항목 | 값 |
|---|---|
| 작업 폴더 | `…/PRJ-GM-팀장님 광고 보고서 자동화-260527/TSK-phase3.5-슬랙으로받을수있게하기/` |
| 작성일 | 2026-06-03 |
| 진행 단계 | **✅ Slack 봇 E2E 성공 + 표시버그 보완 완료 (2026-06-04, §10)**: `slack_bot.py` 구현 + 토큰 발급·`.env` + 봇 기동 + `/report` 실제 업로드 성공. 이후 "비광고 데이터 빈칸" 증상 진단(수식 캐시 부재) → `recalc.py`로 보완(수식→값 치환, 스타일 보존). 봇 통합·재기동 + 기존 보고서 10개 일괄 보정 완료. |
| 다음 트리거 | **봇 상주 방식 결정**(데모=로컬 WSL, 노트북 끄면 다운) + **운영 전환 게이트**(PII 제거 `include_applicants=False` + 법무·DPO + 회사 워크스페이스 + 호스팅 GCP/Oracle/서버리스). 데이터 다음 단계는 **어드민 RAW DATA BigQuery 적재 설계/구현**(phase3 `HANDOFF-OmO.md` §17). (선택) v2: 모달 `--ad` 옵션·자연어 트리거 |
| 계획서 | `2026-06-03-슬랙-보고서봇-계획서.md` (§1~§15, 특히 §15 Slack 로컬 데모) |
| 엔진(재사용) | `../TSK-phase3-…/pipeline/` (`make_report.py` / `build_finalresult_bq.build_full`) |
| 선행 이데이션 | `NOT-아이데이션-슬랙말고다른채널은없나-260527/` (Discord 결정 → **본 phase에서 Slack으로 반전**) |

---

## 0. 한 줄 요약

phase3 보고서 엔진(BigQuery→Excel)을 **Slack 로컬 데모로 먼저 트리거**한다: 내 WSL에서 `slack_bot.py` 실행 → Slack `/report` 슬래시커맨드 → 모달에서 **시작일·종료일 선택** → 3초 내 ack → 로컬 Python이 엔진 실행 → 생성된 **.xlsx를 같은 채널에 업로드**. **서버 배포 전 UX 검증 단계.**

---

## 1. 무엇인가 / 범위

- **채널 레이어만** 담당(엔진 무수정, RULE-4). phase3 `build_full(start, end)` 호출 → 산출 `.xlsx`를 Slack 채널에 첨부.
- **Pull-only** (자동 스케줄링 없음, 요청 시에만 — RULE-2).
- v1 = Slack 단일 채널.

---

## 2. 핵심 결정 (확정)

| 항목 | 결정 |
|---|---|
| **채널** | 이데이션은 Discord 채택했으나 → **Slack으로 반전** (정량분석 1위 복귀, "슬랙 말고" 제약 해제) |
| **입력** | 슬래시커맨드 `/report` + **모달 datepicker 2개**(시작/종료) |
| **연결** | **Socket Mode** (공개 URL 불필요 — 내부망/WSL 적합) |
| **SDK / 업로드** | `slack_bolt`(Python) / `files_upload_v2` (`files.upload`은 폐기) |
| **토큰** | `xoxb-`(봇) + `xapp-`(앱-레벨). **본인이 발급** → 환경변수(계정 공유 아님) |
| **개인정보(PII)** | **파일럿=유지**(비공개 채널+본인 한정+짧은 보관) / **타인 활용(운영) 전=제거** |
| **진행 방식** | **1차=Slack 로컬 데모(현 WSL, $0)**. 운영은 별도: GCP e2-micro US 실질 ~$3~4/월(외부 IPv4), Oracle Always Free $0, 또는 HTTP 서버리스 후보 |

---

## 3. 엔진 인터페이스 (phase3, 재사용·무수정)

- 진입: `build_finalresult_bq.build_full(start: date, end: date) -> (out_path, gdays)`
- 출력: `보고서_최종/FINALRESULT-디벨로켓_보고서_{시작}_{종료}.xlsx` (~189KB)
- 데이터: 광고 3사=BigQuery / 비광고(루커·어드민·캠관리·목표)=`manual_rawdata/` 수기
- 소요: 수십 초~수 분 / 인증: BQ 서비스계정 키(phase3 §12.1)
- (CLI) `python3 make_report.py --start YYYY-MM-DD --end YYYY-MM-DD`

---

## 4. 사용자 흐름

`/report` → 모달(시작·종료 datepicker) → **ack(3초 내)** → "📊 생성 중…" → `build_full()` → **`files_upload_v2`(.xlsx) + 완료 메시지**

---

## 5. 다음 할 일 (Slack 로컬 데모 착수 순서)

0. **로컬 CLI 단독 확인**
   - `../TSK-phase3-raw데이터-API자동수집-260531/pipeline/`에서 `python make_report.py --start 2026-03-23 --end 2026-06-02` 실행
   - `보고서_최종/FINALRESULT-...xlsx` 생성 확인
1. **개인 Slack 워크스페이스에 앱 생성 + 토큰 2개 발급** (계획서 §13.1·§15)
   - api.slack.com/apps → Socket Mode ON(`xapp-`, `connections:write`) → `/report` 커맨드 → bot scopes(`commands`/`chat:write`/`files:write`) → Install → `xoxb-` → private 채널에 봇 초대
2. **로컬 환경변수 설정**
   - `SLACK_BOT_TOKEN`, `SLACK_APP_TOKEN`, `GOOGLE_APPLICATION_CREDENTIALS`
   - 토큰/키는 문서·공유폴더에 기록하지 않음
3. **`slack_bot.py` 골격 작성**
   - 슬래시 → `views_open` 모달 → `view_submission` ack → 백그라운드 thread → `build_full` 또는 `make_report.py --start --end` → `files_upload_v2`
   - `try/except`로 실패 메시지 회신 필수
4. **현 WSL에서 Slack 데모 테스트**
   - Slack `/report` → 날짜 선택 → 로컬 Python 보고서 생성 → 같은 채널에 `.xlsx` 업로드
   - PII 유지 파일럿이므로 **비공개 채널/본인 한정/테스트 후 파일 삭제**
5. **(운영 전환 게이트)** PII 제거 모드(`include_applicants=False`) + 법무·DPO 승인 + 회사 워크스페이스 + 운영 호스팅(GCP/Oracle/서버리스) 재결정

---

## 6. 막힌 것 / 미결

| 항목 | 상태 |
|---|---|
| Slack 봇 토큰 발급 | 🟢 **완료 (2026-06-04)**: `xoxb-`(봇)+`xapp-`(앱-레벨) 발급 → `.env` 설정 |
| `slack_bot.py` 구현 | 🟢 **완료 (2026-06-04, §10)**: 기동·연결 검증. **Slack E2E 사용자 테스트만 남음** |
| PII 제거 모드 구현 | ⬜ 운영 전환 시 (`include_applicants` 플래그) |
| IT 협의(봇 호스팅) | 🟡 운영 시점 |
| 회사 Slack 워크스페이스 | 🟡 운영 시점 (현재 개인 WS) |

---

## 7. 리스크

- ⚠️ **파일럿이 실제 PII를 개인 Slack(미국 SaaS)에 업로드** = 개인정보보호법(위수탁+국외이전) 노출. → 완화: 비공개 채널+본인 한정+짧은 보관, **운영 전 반드시 제거**. (법률자문 아님, 운영 전 법무·DPO 확인)
- 봇 상주: 로컬 데모는 노트북/WSL 종료·절전 시 다운. 운영은 GCP e2-micro/Oracle Always Free/HTTP 서버리스 중 재결정.
- 구글 백필 미완료 구간은 0 (엔진 특성 그대로).
- Cloud Run은 Socket Mode에는 부적합(60분 timeout+reconnect+상시과금). 단 HTTP Events/서버리스 재설계 시 후보.

---

## 8. 환경 / 도구

- WSL2 Ubuntu, Python 3.13, `google-cloud-bigquery 3.41.0`, `openpyxl 3.1.5` (설치됨)
- **추가 설치 예정**: `pip install slack_bolt python-dotenv` (dotenv는 선택)
- BQ 서비스계정 키: phase3 §12.1 경로 (봇 프로세스가 접근 가능해야)
- 운영 시 GCP VM은 **서비스계정 부착(ADC)**로 JSON 키 제거 권장. 로컬 데모는 `GOOGLE_APPLICATION_CREDENTIALS` 사용

---

## 9. 관련 파일 / 링크

- **계획서**(본 phase 핵심): `2026-06-03-슬랙-보고서봇-계획서.md`
- 이데이션 PRD/HANDOFF: `NOT-아이데이션-슬랙말고다른채널은없나-260527/`
- 엔진: `../TSK-phase3-raw데이터-API자동수집-260531/pipeline/` (`make_report.py`, `build_finalresult_bq.py`, `build_full`)
- phase3 인계서: `../TSK-phase3-…/HANDOFF-OmO.md` (§13~§16 = make_report 흐름·날짜/누적/탭제목, **§17 = 어드민 RAW DATA BigQuery 적재 설계**)

### Slack 공식 문서
- Slash commands: https://docs.slack.dev/interactivity/implementing-slash-commands
- Modals: https://docs.slack.dev/surfaces/modals
- Socket Mode: https://docs.slack.dev/apis/events-api/using-socket-mode
- Bolt Python(Socket Mode): https://docs.slack.dev/tools/bolt-python/concepts/socket-mode
- files_upload_v2: https://docs.slack.dev/tools/python-slack-sdk/web

---

**완료**: 계획·선행확인·비용/서버리스/로컬 데모 검토 종결 + **`slack_bot.py` 구현·기동 성공(§10)**. **다음 트리거**: Slack에서 `/report` 실제 실행 → 모달 날짜선택 → `.xlsx` 채널 업로드 E2E 확인.

---

## 10. 세션 로그 — Slack 봇 구현 + 로컬 기동 성공 (2026-06-04)

> 산출물: **`slack_bot.py`(Socket Mode 봇) 구현 + slack_bolt 설치 + Slack 앱/토큰 2개 발급 + `.env` 보안설정 + 봇 로컬 기동·연결 검증.**
> 핵심: 봇이 떠서 Slack에 붙고 BigQuery 인증까지 통과. **남은 건 사용자가 Slack에서 `/report`를 눌러보는 E2E 1건.**

### 10.1 구현한 파일 (`TSK-phase3.5-…/`)
| 파일 | 내용 |
|---|---|
| `slack_bot.py` | Socket Mode 봇 본체. `/report`→모달(시작·종료 datepicker)→ack→백그라운드 thread→`build_finalresult_bq.build_full(start,end)`→`files_upload_v2`. 엔진 무수정 import(RULE-4) |
| `.env.example` | 토큰/키 환경변수 템플릿(플레이스홀더). 실제값은 `.env`로 |
| `.env` | **실제 토큰 보관(gitignore됨, 권한 600)**. `SLACK_BOT_TOKEN`/`SLACK_APP_TOKEN`/`GOOGLE_APPLICATION_CREDENTIALS` |
| `requirements.txt` | `slack_bolt>=1.28.0`, `python-dotenv>=1.0.0` |
| `.gitignore` | `.env`·`*.json`(키)·`__pycache__` 커밋 차단 |

### 10.2 slack_bot.py 설계 핵심 (계획서 §7 + §14.6 보완 전부 반영)
- **RULE-4**: phase3 엔진 무수정. `PIPELINE_DIR`(기본 `../TSK-phase3-…/pipeline` 자동탐지)를 sys.path에 넣고 `build_finalresult_bq.build_full`만 호출.
- **3초 ack**: 슬래시·모달제출 즉시 ack, 무거운 작업은 daemon thread 분리.
- **try/except 실패 회신**: `build_full`/`files_upload_v2` 실패 시 같은 채널에 사유 메시지(`_run_report`/`_safe_post`). 채널 업로드 실패 시 "봇 초대 확인" 안내 + 생성 파일 경로 회신.
- **모달 open 경로 BQ 조회 금지**: 최신 적재일은 **봇 기동 시 1회만** 조회·캐시 → 모달은 즉시 응답(latest end = 네이버/메타/구글 MAX).
- **날짜 검증**: 시작>종료 시 `ack(response_action="errors")`로 모달 인라인 에러.
- **토큰 없으면 graceful exit**: `SLACK_BOT_TOKEN`/`SLACK_APP_TOKEN` 미설정 시 명확한 메시지로 종료.

### 10.3 Slack 앱 설정 (사용자가 api.slack.com/apps에서 수행)
- 앱 생성(From scratch, 개인 워크스페이스) → 앱 이름 `marketing report`
- **Socket Mode ON** → 앱-레벨 토큰 `xapp-`(scope `connections:write`) 발급
- **Slash Commands** `/report` 등록 (Socket Mode라 Request URL 불필요)
- **OAuth & Permissions → Bot Token Scopes**: `commands` + `chat:write` + `files:write` (3개)
- **Install to Workspace** → 봇 토큰 `xoxb-` 발급
- 봇을 **비공개 채널에 초대**(`/invite @marketing report`) 필요 ← E2E 전 필수
- ⚠️ token rotation/PKCE/Redirect URLs/IP 제한은 **전부 옵트인 안 함**(데모 불필요)

### 10.4 보안 조치 (중요)
- 사용자가 토큰을 처음에 **`.env.example`(커밋 대상)에 직접 입력** → 유출 위험 발견.
- 조치: 비밀값을 **`.env`로 이전**(값 비노출, 권한 600) + **`.env.example`은 플레이스홀더로 복원**. `.gitignore`에 `.env` 포함 확인.
- BQ 서비스계정 키 경로는 phase3 §12.1과 동일(`bq.py` DEFAULT_KEY 폴백 있음).

### 10.5 기동 검증 결과 (2026-06-04 21:5x, PASS)
```
[init] 모달 기본 종료일 = 2026-06-03 (BigQuery 최신 적재일)   ← BQ 인증·조회 OK
[start] Slack Socket Mode 연결 중…
⚡️ Bolt app is running!                                       ← Socket Mode WebSocket 연결 OK
```
- 사전 정적검증도 PASS: `py_compile` / 모달 블록구조(`start_block`·`end_block`) / `private_metadata` / 엔진 import / no-token graceful exit / SocketModeHandler import.
- ✅ **E2E 성공 (2026-06-04)**: 사용자가 `#마케팅-보고서` 채널에서 `/report` → 모달 날짜선택 → 보고서 생성 → `.xlsx` 채널 업로드까지 정상 동작 확인. (단 이때 "비광고 데이터 빈칸" 증상 발견 → §10.8에서 보완)

### 10.6 실행 방법
```bash
cd "…/TSK-phase3.5-슬랙으로받을수있게하기"
python3 slack_bot.py        # "⚡️ Bolt app is running!" 뜨면 Slack에서 /report
# (.env에 SLACK_BOT_TOKEN/SLACK_APP_TOKEN/GOOGLE_APPLICATION_CREDENTIALS 필요)
```
- 의존: `slack_bolt 1.28.0`, `python-dotenv 1.2.2`(설치됨), phase3 엔진(`google-cloud-bigquery`/`openpyxl`)
- ⚠️ 로컬/WSL 종료·절전 시 봇 다운. daemon thread는 프로세스 재시작 시 작업 유실(재요청 필요).

### 10.8 세션 로그 — "비광고 데이터 안 보임" 진단·보완 (2026-06-04, E2E 후)

> 증상: Slack E2E로 `/report` 성공·파일 업로드까지 됐으나, 받은 보고서에서 **"BigQuery 광고 데이터는 보이는데 나머지(루커/어드민/캠관리/목표·KPI)가 빈칸"**.

**진단 (데이터 누락 아님 — 수식 캐시 문제):**
- 비광고 데이터는 **실제로 다 들어있음**: 루커 PV(예산시트 T열), 어드민 리드(U열, 매체별 V/W/X/Y), 모집현황(`1. 디벨로켓 모집 현황` 시트), 지원자목록(`3. 지원자목록` 759행), 목표(수식 E열).
- 메인 대시보드(KPI·모집현황·합계·매체비교)는 **전부 수식**(`='2. 예산 집행 현황'!T2`, `=SUM(...)`, 타 시트 참조).
- **근본원인**: openpyxl이 저장 시 수식의 **캐시 계산값(`<v>`)을 비움**. 출력엔 `fullCalcOnLoad="1"`이 있어 **Excel은 열 때 재계산→정상**이지만, **Slack 미리보기·구글시트·비Excel 뷰어는 계산을 안 해 빈칸**. BigQuery 일별 원시값만 리터럴이라 그것만 보였던 것. (기존 모든 보고서가 동일 상태였고, 팀은 Excel로 열어 정상으로 봤음)

**보완 (`recalc.py` 신규, phase3 무수정=RULE-4):**
- `formulas` 라이브러리(pip, sudo 불필요)로 워크북 전체 계산 → **openpyxl로 원본을 열어 수식셀 `.value`만 계산값으로 치환**. 스타일/서식/병합/열폭 보존(값만 교체). 결과=어떤 뷰어에서도 값이 보이는 스냅샷.
- LibreOffice 헤드리스가 가장 충실하나 **sudo 불가로 설치 못 함** → `formulas`+openpyxl 조합 채택.
- 봇 통합: `slack_bot._run_report`가 `build_full` 후 업로드 직전 `recalc.recalc_to_values(out)` 호출(실패해도 업로드는 진행). 새 코드로 봇 재기동 완료(PID 갱신).
- **기존 보고서_최종 10개 일괄 보정 완료**(수식 706~846개씩 → 값). 사용자는 재다운로드만 하면 됨.
- 검증: 5/1~5/28 보고서 → 방문자 81,341 / 리드 407 / 상담 117 / HRD 68 / 총집행 97,295,497 / 모집현황 과정명 표시, **잔여 수식 0**. `formulas` 계산값=파싱 로그(리드 407)와 일치.
- 의존 추가: `pip install formulas` (numpy/schedula 등 동반). `requirements.txt` 반영.

**주의/트레이드오프:**
- 치환 후 보고서의 수식은 **정적 스냅샷**(라이브 수식 아님). 배포용 보고서엔 적합. 라이브 수식이 필요하면 엔진 원본 흐름을 Excel로 열면 됨.
- `recalc.py`는 멱등(이미 값이면 0개 치환). CLI: `python3 recalc.py <보고서.xlsx>`.
- 봇 종료 사고 주의: `pkill -f slack_bot.py`는 **명령줄 자기매칭으로 셸까지 죽임** → PID 기준(`ps|awk '/[s]lack_bot/'`)으로 종료할 것.

### 10.9 다음 단계
1. ~~**Slack E2E**~~ ✅ 완료 (§10.5) + ~~표시버그 보완~~ ✅ 완료 (§10.8). 사용자가 `/report` 재실행해 값이 다 채워진 보고서 받는지 최종 눈으로 확인만 남음.
2. **(선택) v2**: 모달에 `--ad`(광고전용) 옵션, 자연어 트리거(계획서 §12).
3. **데이터 다음 단계**: 어드민 RAW DATA를 BigQuery에 적재해 `manual_rawdata` 의존 제거. 어드민이 BigQuery에 직접 POST하는 방식이 아니라 **서버 사이드 수집 API/배치 적재 레이어**를 두는 구조가 권장됨(phase3 §17).
4. **🚩 운영 전환 게이트(타인 활용 직전)**: PII 제거 모드(`include_applicants=False`/마스킹) + 법무·DPO 승인 + 회사 워크스페이스 + 호스팅(GCP e2-micro/Oracle Always Free/HTTP 서버리스) 재결정 (계획서 §13.2·§13.3·§14).
5. **봇 상주**: 데모는 로컬(노트북 끄면 다운). 운영은 systemd/nohup 또는 VM/서버리스.
