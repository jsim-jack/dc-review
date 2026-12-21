# dc-review — 카메라 중고거래 가격동향 주간/일간 TOP 5 자동화 시스템

- **GitHub Repository:** `https://github.com/jsim-jack/dc-review`
- **GitHub Pages 대시보드:** `https://jsim-jack.github.io/dc-review/`
- **기획서 HTML 뷰어:** `https://jsim-jack.github.io/dc-review/plan_viewer.html`

## 프로젝트 개요
중고 카메라 구매 여정(8단계) 중 가장 시간이 오래 걸리는 **1~4단계(물건 선택 → 신품가 파악 → 시세 비교 → 최저가·최상 매물 탐색)**를 멀티 에이전트로 자동화하고, **5단계(판매자 연락)**로 바로 이어지는 사이트별 최저가 약식 링크와 인기 리뷰 정보를 제공합니다.

## 초기 세팅 방법 (최초 1회)
1. 이 패키지의 모든 파일과 폴더를 `https://github.com/jsim-jack/dc-review` 저장소 루트에 업로드(Push)합니다.
2. GitHub 저장소 **Settings → Pages → Build and deployment**에서 Source를 `Deploy from a branch`, Branch를 `main` / `/docs` 폴더로 지정해 저장합니다.
3. 저장소의 `data/requests/queue.json`을 팀장 요청 큐로 사용합니다. 에이전트 inbound webhook이나 webhook secret은 필요하지 않습니다.
4. Pickle은 하루 1회, Muse는 하루 1~2회 또는 수동 확인 주기로 공개 Raw 큐를 읽도록 각 에이전트 런타임에 설정합니다. 저장소 파일만으로 외부 에이전트를 깨울 수는 없으며, 10분 단위 폴링은 사용하지 않습니다.
5. 각 에이전트에 본인 지침서 경로(`agents/roles/*.md`)와 저장소 주소를 최초 1회 등록합니다. Pending 요청이 있으면 target 상태를 `running`으로 선점하고, 완료 후 `processed_by`와 target 상태를 갱신합니다.

## 디렉토리 구조
```text
dc-review/
├── PLAN.md                       # 마스터 기획서 (사용자 관리 · 버전관리)
├── config/
│   ├── ui_fields.json            # 기기별 UI 노출 다나와 스펙 ON/OFF 설정
│   ├── schedule.json             # 실행 주기 설정 (daily / weekly 전환)
│   ├── filter_rules.json         # 정상동작/리셀러 7일 중복/상태 정형화 규칙
│   └── target_models.json        # 표준 모델명 및 명기이력(Y/N) 마스터
├── agents/
│   ├── INSTRUCTIONS.md           # 전체 에이전트 공통 지침서
│   └── roles/                    # 에이전트별 상세 역할 지침서
├── logs/
│   ├── daily/YYYY-MM-DD.md       # 일간 에이전트 상세 작업·소통 로그 (매일 신규 생성)
│   ├── requirements/REQ_CHANGES.md # 사용자 중간 수정/추가 요구사항 변경 이력
│   └── SESSION_LOG.md            # 세션 이어하기용 팀장 장기 기억 요약
├── data/
│   ├── requests/queue.json       # 팀장 요청 Pull 큐 및 대상별 처리 상태
│   ├── raw/                      # 에이전트별 원시 수집 JSON
│   └── rankings/                # 집계 랭킹 JSON
├── scripts/validate_raw.py       # GitHub Actions용 데이터 무결성 검증 스크립트
├── docs/                         # GitHub Pages 공개 대시보드 및 기획서 뷰어
└── .github/workflows/relay_pipeline.yml # 이벤트 기반 에이전트 릴레이 워크플로우
```
