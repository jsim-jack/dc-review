# SESSION_LOG — 활성 세션 메모

- **갱신일:** 2026-12-22
- **목적:** 새 대화가 빠르게 현재 작업을 이어가도록 최소 정보만 유지한다. 요구사항의 전체 이력은 `logs/requirements/REQ_CHANGES.md`, 과거 세션 스냅샷은 `logs/archive/SESSION_HISTORY.md`를 필요할 때 조회한다.

## 현재 상태
- **저장소:** `https://github.com/jsim-jack/dc-review` · 브랜치 `main`
- **최신 Push:** `731db72` — 일일 자율 수집 및 완료 알림 흐름.
- **현재 변경:** REQ-013 relay 직렬화/로그 소유권 분리와 REQ-014 GitHub Pages Actions 배포 workflow. 변경 확인 및 승인 대기, 아직 커밋 전.
- **요청 큐:** 팀장 요청 큐 구조를 제거하기로 결정. 큐·라우터·validator 제거는 이번 변경에 포함.
- **운영 흐름:** Pickle 07:00 KST, Muse 07:30 KST에 최신 main 설정을 읽고 자체 실행하도록 구성. 실제 외부 스케줄 등록은 각 에이전트 런타임에서 별도 확인이 필요.
- **로그 소유권:** `logs/daily/YYYY-MM-DD.md`는 `build_rankings.py`만 생성·수정한다. Pickle/Muse는 `YYYY-MM-DD_pickle.md` / `YYYY-MM-DD_muse.md` 또는 JSON `memo` 필드를 사용한다.
- **알림:** 당일 pickle.json과 muse.json이 모두 있을 때 날짜별 marker가 없고 Telegram secrets가 설정된 경우 최종 리포트 1회 발송. 매일 09:00 KST 누락 파일은 한 줄 경고.
- **Pages 배포:** `.github/workflows/deploy_pages.yml`이 `docs/**` Push, 수동 실행, relay workflow 성공 완료 뒤 `./docs`를 배포한다. 저장소 Pages Source는 `GitHub Actions`로 설정해야 한다.

## 확정 결정
- 가격 집계, 정상동작 필터, 리셀러 7일 중복 제거 등 제품 기준은 `PLAN.md`와 `config/*.json`을 기준으로 한다.
- Muse 리뷰는 게시물별 `summary`, 작성자가 언급한 `pros`/`cons`를 담고 근거 없는 장단점은 추측하지 않는다.
- GitHub Pages는 `/docs` 배포를 위해 설정·랭킹 JSON을 `docs/` 아래에 동기화한다.
- Telegram secrets는 Actions secrets로만 관리하고 로그에 노출하지 않는다.

## 이어서 할 일
1. Pickle/Muse 외부 런타임의 일일 실행 시각 등록 여부를 확인한다.
2. Telegram secrets가 저장소 Actions에 설정돼 있는지 확인한다.
3. 워크플로 변경 승인 후 커밋·Push하고, GitHub Actions에서 양 파일 완성/누락 경로를 확인한다.

## 과거 기록
- 이전 세션 요약은 `logs/archive/SESSION_HISTORY.md`에 보존한다. 오래된 액션 아이템은 기록 당시의 내용이며, 현재 상태는 이 파일과 저장소 커밋으로 판단한다.
