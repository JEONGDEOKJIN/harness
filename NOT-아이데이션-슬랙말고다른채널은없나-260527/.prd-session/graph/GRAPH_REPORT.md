# Graph Report — Round 1

Generated: 2026-05-27T00:00:00+09:00

## Summary

- Total nodes: **14**
  - Entity: 3 (Notion API / Discord API / Data Source+Storage)
  - Concept: 5 (Persona A / Personas Secondary / KPI-7 / UX Principles / MoSCoW)
  - Risk: 3 (Notion Realtime Gap / Governance & Compliance / Scope Creep+Pull vs Push)
  - Vision: 2 (V1 Natural Language Interface / V2 Moonshots)
  - Decision: 1 (D-R1 conditional + R2 agenda)
- Total edges: **30**
- God-nodes: **6** (degree >= 5)
- Orphans: **0**

## God-Nodes (must appear in final PRD Goals/Functional Requirements)

| Node | Type | Degree | Wiki Page | 매핑 권고 |
|---|---|---|---|---|
| **kpi-channel-scorecard** | Concept | **8** | [[wiki/concepts/kpi-channel-scorecard]] | Functional Requirements 1순위 — 채점표 정의가 PRD 의사결정 도구 |
| **persona-team-lead** | Concept | 5 | [[wiki/concepts/persona-team-lead]] | Goals → "G1 팀장 1인 셀프서비스" / User Stories |
| **ux-design-principles** | Concept | 5 | [[wiki/concepts/ux-design-principles]] | Functional Requirements + NFR(접근성) |
| **notion-api** | Entity | 5 | [[wiki/entities/notion-api]] | Functional Requirements — 채널 어댑터 사양 |
| **risk-governance-and-compliance** | Risk | 5 | [[wiki/risks/risk-governance-and-compliance]] | Open Questions / Risks 섹션 1순위 |
| **r1-conditional-and-r2-agenda** | Decision | 5 | [[wiki/decisions/r1-conditional-and-r2-agenda]] | Decisions / Process History 섹션 |

**Gate 통과 조건**: 위 6개 god-node가 모두 최종 PRD §3 Goals 또는 §4 Functional Requirements (또는 §10 Risks / §6 Open Questions로 명시 매핑)에 등장해야 함. 누락 시 Gate FAIL.

## Orphans

없음. 모든 노드가 1개 이상 엣지로 연결됨.

## Top Edges by Degree Contribution

가장 흐름의 핵심에 있는 엣지들 (god-node 간 연결 우선):

| # | Edge | Type | Confidence |
|---|---|---|---|
| 1 | `vision-moonshots` → `kpi-channel-scorecard` | ENABLES | EXTRACTED |
| 2 | `kpi-channel-scorecard` → `ux-design-principles` | ENABLES | EXTRACTED |
| 3 | `kpi-channel-scorecard` → `notion-api` | CO_OCCURS | EXTRACTED |
| 4 | `r1-conditional-and-r2-agenda` → `kpi-channel-scorecard` | CO_OCCURS | EXTRACTED |
| 5 | `vision-natural-language-data-interface` → `persona-team-lead` | ENABLES | EXTRACTED |
| 6 | `risk-governance-and-compliance` → `notion-api` | THREATENS | EXTRACTED |
| 7 | `r1-conditional-and-r2-agenda` → `risk-governance-and-compliance` | MITIGATES | EXTRACTED |
| 8 | `risk-notion-realtime-gap` → `ux-design-principles` | THREATENS | EXTRACTED |
| 9 | `persona-team-lead` → `kpi-channel-scorecard` | CO_OCCURS | EXTRACTED |
| 10 | `persona-team-lead` → `ux-design-principles` | REQUIRES | EXTRACTED |

## Confidence 분포

- EXTRACTED: 27 (90%)
- INFERRED: 3 (10%)
- AMBIGUOUS: 0

## Round Delta (Round 1 = 첫 라운드)

- New nodes this round: 14 (전체)
- New edges this round: 30 (전체)
- Promoted to god-node: 6 (전체 god-node가 신규)
- Demoted from god-node: 0

## R2 의제 그래프 신호

- `risk-governance-and-compliance` 노드가 4개 노드(personas-secondary, notion, discord, data-source)를 위협 → **R2 Q1(거버넌스) 단일 질문이 최대 4개 노드의 리스크 상태를 동시 해소 가능** ⇒ R2 우선순위 1
- `kpi-channel-scorecard` god-node로서 R2에서 정량화(1~5점 척도 정의) + sub-axis 6·7 추가가 모든 채점 흐름을 잠금
- 모든 Risk 노드는 r1-conditional-and-r2-agenda Decision에 의해 MITIGATES 엣지로 연결됨 → R2 액션 항목이 실행되면 그래프 전체가 안정

## Visualization

`graph/graph.html`을 브라우저에서 열어 force-directed 그래프 확인 가능. d3.js CDN 사용 (오프라인 미지원).
