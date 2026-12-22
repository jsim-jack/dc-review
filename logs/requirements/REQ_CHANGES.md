# 사용자 요구사항 변경 이력 (REQ_CHANGES.md)

| 변경 ID | 일시 | 사용자 요청 요약 | 처리 주체 | 반영 파일 | 영향받는 에이전트 |
| :---: | :---: | :--- | :---: | :--- | :--- |
| `REQ-001` | 2026-12-20 | 리셀러 상위노출 동일 반복 게시물 제외(7일), 6/3/1M·주간 등록/완료수, 사기피해 접수건 추가 | 초기 기획 | `PLAN.md`, `config/filter_rules.json` | Pickle, Python, Gemini |
| `REQ-002` | 2026-12-20 | 신품/중고품 모두 최저·최고가 병기 및 플랫폼별 가격대(`SLR클럽<중고나라<당근`) 반영 | 초기 기획 | `PLAN.md`, `INSTRUCTIONS.md`, `docs/index.html` | Pickle, Python, Gemini |
| `REQ-003` | 2026-12-20 | 다나와 전체 스펙 수집 후 기기별 UI 노출 항목은 GitHub(`config/ui_fields.json`)에서 별도 관리 | 초기 기획 | `config/ui_fields.json`, `docs/index.html` | Pickle, Gemini |
| `REQ-004` | 2026-12-20 | 제품별 인기 리뷰 및 약식 링크 추가 (유튜브·페북·인스타·블로그 / 국내·해외 구분) | 초기 기획 | `PLAN.md`, `INSTRUCTIONS.md`, `docs/index.html` | Muse, Gemini, Bird |
| `REQ-005` | 2026-12-20 | 일간 신규 로그 파일에 에이전트별 상세 작업·핸드오프 이력 기록 및 GitHub Actions 이벤트 기반 릴레이 채택 | 초기 기획 | `PLAN.md`, `.github/workflows/relay_pipeline.yml`, `logs/daily/` | 전체 에이전트 |
| `REQ-006` | 2026-12-21 | 닷츠 역할 무료 Python(GitHub Actions) 전환, 메타 뮤즈 1단계 시장조사 합류, 제미나이 웹 Gem을 1단계 총괄 팀장 소통 창구로 확정 | v1.1 업데이트 | `PLAN.md`, `scripts/build_rankings.py`, `.github/workflows/relay_pipeline.yml`, `agents/roles/gemini_team_lead.md`, `agents/roles/muse_researcher.md`, `agents/GEMINI_GEM_PROMPT.md`, `docs/index.html` | Pickle, Muse, Python, Gemini |
| `REQ-007` | 2026-12-21 | GitHub Pages가 `/docs`만 배포하는 경우에도 UI 설정과 최신 랭킹을 불러오도록 빌드 산출물을 `docs/` 아래로 동기화 | 팀장 작업 | `PLAN.md`, `scripts/build_rankings.py`, `.github/workflows/relay_pipeline.yml`, `docs/index.html` | Python, Gemini |
| `REQ-008` | 2026-12-21 | Muse 리뷰마다 게시자 관점의 제품 장점·단점과 요약을 기록하고 대시보드에 표시하며, 지침 변경 시 자동 재수집 알림 | 사용자 요청 | `agents/roles/muse_researcher.md`, `agents/INSTRUCTIONS.md`, `docs/index.html`, `.github/workflows/muse_instruction_relay.yml`, `PLAN.md` | Muse, Python, Gemini |
| `REQ-009` | 2026-12-21 | 사용자는 팀장에게만 수집을 지시하고 팀장이 필요한 Pickle/Muse를 선택·호출하도록 중앙 명령 라우터를 추가하며 개별 수집기 일정 제거 | 사용자 요청 | `team-lead/commands/`, `.github/workflows/team_lead_command.yml`, `.github/workflows/relay_pipeline.yml`, `agents/roles/gemini_team_lead.md`, `agents/roles/pickle_crawler.md`, `agents/roles/muse_researcher.md`, `agents/GEMINI_GEM_PROMPT.md`, `agents/INSTRUCTIONS.md`, `PLAN.md` | Gemini, Pickle, Muse |
| `REQ-010` | 2026-12-21 | 외부 inbound webhook이 없는 환경에 맞춰 상태 포함 Pull 큐를 도입하고 Pickle/Muse 저빈도 확인·중복 방지 적용; webhook 없이 큐/Issue 갱신 | 사용자 요청 | `data/requests/queue.json`, `.github/workflows/team_lead_command.yml`, `.github/workflows/muse_instruction_relay.yml`(제거), `agents/roles/pickle_crawler.md`, `agents/roles/muse_researcher.md`, `agents/roles/gemini_team_lead.md`, `agents/GEMINI_GEM_PROMPT.md`, `agents/INSTRUCTIONS.md`, `PLAN.md`, `README.md` | Gemini, Pickle, Muse |
| `REQ-011` | 2026-12-22 | 랭킹 빌드·커밋 후 KST 날짜 기준 대시보드/랭킹/로그 링크를 Telegram Bot API로 전송하고, secret 미등록 시 실패 없이 건너뛰기 | 사용자 요청 | `.github/workflows/relay_pipeline.yml` | Python, Gemini |
