# dc-review — 카메라 중고거래 가격동향 주간/일간 TOP 5 자동화 시스템

- **GitHub Repository:** `https://github.com/jsim-jack/dc-review`
- **GitHub Pages 대시보드:** `https://jsim-jack.github.io/dc-review/`
- **기획서 HTML 뷰어:** `https://jsim-jack.github.io/dc-review/plan_viewer.html`

## 프로젝트 개요
중고 카메라 구매 여정(8단계) 중 가장 시간이 오래 걸리는 **1~4단계(물건 선택 → 신품가 파악 → 시세 비교 → 최저가·최상 매물 탐색)**를 멀티 에이전트로 자동화하고, **5단계(판매자 연락)**로 바로 이어지는 사이트별 최저가 약식 링크와 인기 리뷰 정보를 제공합니다.

## 초기 세팅 방법 (최초 1회)
1. 이 패키지의 모든 파일과 폴더를 `https://github.com/jsim-jack/dc-review` 저장소 루트에 업로드(Push)합니다.
2. GitHub 저장소 **Settings → Pages → Build and deployment**에서 Source를 `GitHub Actions`로 설정합니다. `.github/workflows/deploy_pages.yml`이 `docs/`를 배포합니다.
3. Pickle 런타임은 매일 07:00 KST, Muse 런타임은 매일 07:30 KST에 실행되도록 각각 등록합니다. 실행 때마다 저장소 `main`의 최신 설정과 역할 지침을 읽고 당일 JSON을 Push합니다. 저장소 Actions는 외부 수집기를 직접 깨우지 않으므로 이 정기 실행 등록은 에이전트 플랫폼에서 해야 합니다.
4. `TELEGRAM_TOKEN` 및 `TELEGRAM_TO`를 Actions secrets에 등록합니다. 두 당일 raw 파일이 모두 있으면 최종 리포트를 한 번 보내며, 매일 09:00 KST 누락 파일이 있으면 Telegram 경고를 보냅니다. 미등록 시 알림만 건너뜁니다.
5. 각 에이전트에 본인 지침서 경로(`agents/roles/*.md`)와 저장소 주소를 최초 1회 등록합니다.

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
│   ├── daily/YYYY-MM-DD.md       # build_rankings.py 전용 일간 집계 로그
│   ├── daily/YYYY-MM-DD_pickle.md # Pickle 수집 상세 로그
│   ├── daily/YYYY-MM-DD_muse.md  # Muse 수집 상세 로그
│   ├── requirements/REQ_CHANGES.md # 사용자 중간 수정/추가 요구사항 변경 이력
│   └── SESSION_LOG.md            # 세션 이어하기용 팀장 장기 기억 요약
├── data/
│   ├── raw/                      # 에이전트별 원시 수집 JSON
│   └── rankings/                # 집계 랭킹 JSON 및 Telegram 발송 마커
├── scripts/validate_raw.py       # GitHub Actions용 데이터 무결성 검증 스크립트
├── docs/                         # GitHub Pages 공개 대시보드 및 기획서 뷰어
├── .github/workflows/relay_pipeline.yml # 이벤트 기반 에이전트 릴레이 워크플로우
└── .github/workflows/deploy_pages.yml  # docs/를 GitHub Pages로 배포
```
