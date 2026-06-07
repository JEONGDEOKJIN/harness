---
title: KPI-7 채널 채점표 (PM 핵심 의사결정 도구)
category: concept
created_round: 1
last_updated_round: 1
status: active
---

# KPI-7 채널 채점표

## Summary

PM이 제안한 **자기 부정 가능한** 의사결정 KPI. Notion/Discord/Slack을 동일 기준 채점하여 **합계 ≥ Slack +3점인 채널이 1개 이상 존재해야 채택, 없으면 Slack 채택이 valid outcome**. Slack을 "이미 빠뜨린" 입력을 알고리즘적으로 되돌릴 수 있는 안전장치.

## Details

### 5축 (Round 1 PM 초안)

| sub-axis | 의미 |
|---|---|
| 1. 트리거 자연도 | 자연어 "주간 보고서 보내줘"가 얼마나 거부감 없이 인식되는가 |
| 2. 인증 신뢰도 | "팀장만" 권한 검증의 견고성 |
| 3. 파일 전달 품질 | 가공된 리포트의 전달·다운로드 UX |
| 4. 운영 비용 | 월 인프라+SaaS+인건비 |
| 5. 확장성 | 1인 → N인 확산, 다른 보고서 횡 복제 가능성 |

### CEO 권고 추가 축 (R2 반영 조건)

| sub-axis | 의미 |
|---|---|
| 6. phase 3 에이전트 상주 적합성 | 채널 안에서 양방향 대화형 에이전트가 살 수 있는가 |
| 7. 데이터 페치 모듈화 | 채널 선택이 데이터 페치 로직에 종속되지 않는가 |

### 채점 규칙

- 각 축 1~5점 (5점 만점).
- 최대 5축×5점 = 25점 (CEO 7축 채택 시 35점).
- **합계 ≥ Slack +3점**인 채널만 채택. 동률·미달은 Slack 유지.

## Open Items

- 채점은 R2에서 실측 데이터(Tech의 PoC 스파이크, User의 사용자 인터뷰)를 기반으로 수행.
- Devil 비판: "채널 지원 수"를 KPI로 잡지 말 것 → KPI는 사용 빈도×신뢰성 중심. KPI-1~6은 이 원칙 준수.

## Sources

- rounds/round-1-pm.md (5축 원안)
- rounds/round-1-ceo.md (sub-axis 6·7 추가 권고)
- rounds/round-1-devil.md (vanity metric 경고)

## Related

- [[wiki/concepts/moscow-priorities]]
- [[wiki/visions/vision-channel-resident-agent]]
- [[wiki/entities/notion-api]]
- [[wiki/entities/discord-api]]

## History

- Round 1: 초안 (PM); 7축 확장 권고 (CEO); vanity metric 경고 (Devil)
