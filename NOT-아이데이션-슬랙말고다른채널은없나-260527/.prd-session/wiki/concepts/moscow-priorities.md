---
title: MoSCoW 우선순위 (M/S/C/W)
category: concept
created_round: 1
last_updated_round: 1
status: active
---

# MoSCoW 우선순위 (Round 1 PM 초안)

## Summary

PM이 정의한 4라운드 0.5일×4 = 2영업일 이내 클로징을 위한 우선순위. 슬리피지 발생 시 라운드 확장이 아닌 Could → Won't 강등으로 처리.

## Details

### Must (R4 완료까지)

- **M1.** 채널 후보 3종(Slack/Notion/Discord) [[wiki/concepts/kpi-channel-scorecard]] 채점 완료
- **M2.** 트리거 인식 방식 1·2순위 결정 (sub-axis 1)
- **M3.** "팀장 1인" 인증 최소 설계 (sub-axis 2)
- **M4.** raw → 가공 파이프라인의 **진입점만** 정의 (가공 로직은 phase2 본 구현 위임)
- **M5.** Slack을 빠뜨리는 이유 가설 명문화 + 검증 조건

### Should

- **S1.** 파일 전달 포맷 후보 (XLSX 첨부 / 이미지 미리보기 / 호스팅 링크) 1차 선택
- **S2.** 비용 추정 (Notion API rate limit, Discord bot hosting)
- **S3.** Failover (1순위 채널 장애 시 2순위 fallback) 명목 정책

### Could

- **C1.** 임의 기간 발화 ("지난 3일 보내줘") 처리
- **C2.** 다중 사용자 확장 로드맵 한 단락

### Won't (이번 노트 범위 밖)

- **W1.** 광고 데이터 가공 로직 자체 (phase2 본 구현 영역)
- **W2.** 보고서 자동 스케줄링 — 명시적으로 "요청 기반 pull" 모델로 한정
- **W3.** 모바일 앱 별도 개발

## Tensions

- **W2 vs Devil의 push 모델 제안**: Devil은 "주간 정기 보고는 push가 BI 표준" 주장. CEO는 "능동적 대화" 비전 측면에서 pull 유지. **R2 인터뷰로 검증 필요** ([[wiki/contradictions]] C2).
- **W1 vs raw→가공 의제**: Devil은 raw→가공이 본 PRD에 끌려들어오는 scope creep 경고. PM은 진입점만으로 분리. Tech도 phase2 자산 재사용 가능 명시.

## Sources

- rounds/round-1-pm.md (MoSCoW 원안)
- rounds/round-1-devil.md (W2 도전, scope creep 경고)
- rounds/round-1-ceo.md (W2 동의)

## Related

- [[wiki/concepts/kpi-channel-scorecard]]
- [[wiki/risks/risk-scope-creep-and-pull-vs-push]]
- [[wiki/decisions/r1-conditional-and-r2-agenda]]

## History

- Round 1: 초안 (PM); push 모델 도전 (Devil); pull 비전 정합 (CEO)
