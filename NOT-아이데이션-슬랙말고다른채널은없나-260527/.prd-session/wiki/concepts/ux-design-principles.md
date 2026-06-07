---
title: UX 디자인 원칙 (무온보딩 · 요청=회신 · ACK · 파일 포맷)
category: concept
created_round: 1
last_updated_round: 1
status: active
---

# UX 디자인 원칙

## Summary

User Advocate가 정리한 4대 UX 원칙. 팀장(핵심 페르소나)이 봇을 의식하지 않고 일과에 녹아들도록 설계하는 것이 핵심. "채널 선택"보다 상위 결정사항.

## Details

### 1. 무온보딩 원칙

- 팀장에게 매뉴얼을 읽힐 수 없다 → **첫 시도에 무조건 작동**.
- 노션 페이지 최상단 1줄 가이드 + 봇 가입 시 샘플 회신.

### 2. 요청 채널 == 회신 채널

- 노션 코멘트로 요청 → 같은 코멘트 스레드에 회신.
- 디스코드 채널에서 요청 → 같은 채널 메시지에 회신.

### 3. 5초 ACK + 후속 푸시

- 봇이 5초 안에 "보고서 생성 중… (예상 30초)" ack 푸시 필수.
- 무응답은 "고장났나?" 불안 유발.

### 4. 파일 포맷 (다운로드 형식)

- **1순위 .xlsx** (임원 보고 시 그대로 사용)
- **2순위 .pdf** (모바일 미리보기)
- 둘 다 보내거나 "포맷 어느 걸로?" 한 번 묻기.

### 5. 자연어 변형 인식

- "주간 보고서 보내줘" 외 "이번 주 광고 어땠어?", "지난주 결과 줘", "보고서 부탁해" 인식.
- 모르면 **선택지 좁힘 질문**("주간/월간 중 어느 거?").

### 6. 실패 시 경험

- 자연어 해석 실패 → 선택지 좁힘.
- 데이터 미생성 → "화요일 오전에 들어와요. 자동으로 그때 보내드릴까요?"
- 권한 부족 → "팀장님께 권한 요청 메시지 자동 전송할까요?"
- 봇 다운 → phase1 Slack 경로 살아있으면 폴백 안내 ("Slack에서 동일 명령으로 받으실 수 있습니다") — [[wiki/decisions/r1-conditional-and-r2-agenda]] 참조

### 7. 접근성

- WCAG 2.1 AA. 색상 단독 표기 금지(텍스트 prefix).
- 모바일 우선. .xlsx는 모바일 미리보기 가능 첫 화면에 핵심 KPI 요약.
- 이모지 단독 사용 금지(노안/시각장애 고려).

## Tension with Devil

- Devil 비판: "팀장이 자연어 요청을 잘 표현할 거다"는 가정 위험. NLU 정확도 낙관 금지.
- 절충안 (Tech 제안): v1=슬래시 명령·키워드 화이트리스트, v2=LLM intent classifier.
- CEO 거부 신호: G2(인지부담 0) 약화 절대 불가. 슬래시 강제 = 비전 위배.
- **이 긴장은 R2에서 결정 필요** ([[wiki/contradictions]] 비공식 추적).

## Sources

- rounds/round-1-user.md (4 원칙 원안)
- rounds/round-1-tech.md (v1=슬래시 절충안)
- rounds/round-1-ceo.md (G2 약화 거부)
- rounds/round-1-devil.md (NLU 낙관론 경고)

## Related

- [[wiki/concepts/persona-team-lead]]
- [[wiki/concepts/personas-secondary]]
- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/risks/risk-notion-realtime-gap]]
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]]

## History

- Round 1: 초안 (User); 절충안 (Tech); 비전 거부 신호 (CEO); 낙관론 경고 (Devil)
